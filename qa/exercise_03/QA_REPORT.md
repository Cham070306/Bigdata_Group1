# Exercise 03 — Architecture Review và nghiệm thu

**Kết luận CHANGES REQUIRED.** Sơ đồ Draw.io mở được, có thể chọn và chỉnh sửa từng node, đủ sáu tầng và ba luồng nghiệp vụ. Tuy nhiên, phần thuyết minh thành viên 5 còn thiếu trên `main`. Ba khoảng trống ảnh hưởng trực tiếp nghiệm thu là chưa có lập luận năng lực ngoài trung bình mỗi partition, chưa định nghĩa độ trễ cảnh báo từ nguồn tới đích, và chưa xác định Lakehouse giữ đủ event chi tiết hay chỉ giữ rollup. Các điểm này có thể giải quyết bằng tài liệu thiết kế.

## Phiên bản và tiêu chí

- QA ngày 18/12/2026 trên `main@6ce8da4fb0ff3dbd9a26945dd3c76b45a7eacc2a`. `git ls-remote` xác nhận đây là head GitHub. Local `main` ở `2739baf` và chưa có sơ đồ. Sơ đồ được kiểm tra từ snapshot remote-tracking, trùng blob của file mở trong Draw.io. Không đổi branch làm việc.
- **Giảng viên yêu cầu** thiết kế cho 50.000 IoT events/s, cảnh báo dưới 5 giây và lịch sử 2 năm, giải thích từng tầng và các tình huống lỗi. Đối chiếu slide 53, khung sáu tầng và luồng kết hợp tại slide 16–29, ví dụ IoT tại slide 48–51. `BigData_Lecture01.pdf`
- **Nhóm yêu cầu** file Draw.io sửa được, thuyết minh tại `report/exercise_03/`, nêu input/output từng tầng, chọn công nghệ có lý do, đường cảnh báo và lịch sử, khả năng mở rộng, sizing và failure handling. `report/exercise_03/` hiện chỉ có `.gitkeep` nên chưa thể đối chiếu nhất quán giữa bản vẽ và báo cáo tác giả. [README Exercise 03](../../exercise_03/README.md), [Khung báo cáo](../../report/README.md), [Hướng dẫn bài tập](../../HOMEWORK_GUIDE.md)
- **QA bổ sung** kiểm tra peak/skew và ngân sách lỗi theo giả định, đề xuất mốc đo SLO, ACL/KMS, RPO/RTO và thử tải trong tương lai. Slide 53 yêu cầu lập luận thiết kế. Kết quả benchmark, drill khôi phục và triển khai cụm thực tế nằm ngoài phạm vi nghiệm thu này.

## Sơ đồ và sáu tầng

Tệp `exercise_03_iot_architecture.drawio` có một trang, 51 cells, gồm 32 vertices, 17 edges và 2 cells gốc. Sáu swimlane, ID duy nhất, parent và đầu nối đều hợp lệ. Toàn bộ node con nằm trong lane, geometry hợp lệ. Không có hyperlink khai báo trong cells. Draw.io web mở file cục bộ và hiển thị trang “IoT Big Data Architecture v2”. Chọn node Flink làm xuất hiện bảng Style/Text/Arrange và trường Edit Text. Bản gốc được giữ nguyên. [Sơ đồ](../../exercise_03/diagrams/exercise_03_iot_architecture.drawio)

| Tầng | Input → output quan sát được | Review |
|---|---|---|
| Sources | Event JSON/Protobuf từ sensor → buffer/gom gói tại gateway → MQTT/TLS | Hợp vai trò. Cần thời gian chờ gom gói, thời lượng buffer bền và chính sách tràn. |
| Ingestion | MQTT → EMQX/LB → Kafka raw hoặc DLQ | Vai trò EMQX là giao tiếp MQTT và Kafka là log replay. Cạnh valid đi trực tiếp từ EMQX, còn Schema Validation nằm chung node DLQ ở nhánh invalid. Cần chỉ rõ bước kiểm tra cả hai nhánh, thành phần nối EMQX–Kafka và mốc ACK bền. |
| Processing | Kafka → Flink qua lookup, dedupe, threshold/window → alert/rollup. Kafka → Spark → Parquet, rollup, backfill. | Chia stream và batch hợp lý. Phải mô tả trigger alert độc lập hay phụ thuộc watermark/window, bảng Spark ghi và cách replay. |
| Storage | Flink state → RocksDB/checkpoint trên S3, aggregate một phút → hot store, Spark → Iceberg trên S3/MinIO | Storage nằm sau Processing trên bố cục phù hợp với luồng đọc/ghi. Cần xác định bảng raw/rollup, TTL, replication và vai trò Iceberg Catalog. |
| Serving | ClickHouse/TimescaleDB → FastAPI/Redis, Iceberg → Trino/Spark SQL, alert topic → Notification Service | Hợp với dashboard, SQL lịch sử và tách gửi alert. Nêu lựa chọn chính cho mỗi cặp, cache freshness, query cắt qua 30 ngày, cách theo dõi ACK kênh gửi. |
| Consumption | API → Grafana/Web App, Trino → BI/ML, Notification Service → PagerDuty/Slack/SMS/Email | Ba điểm đích rõ. Cần chọn kênh alert dùng để lập luận SLA và chỉ rõ điểm xác nhận nhận cảnh báo. |

Mũi tên nguồn đến đích đều theo chiều dữ liệu, gồm nhánh EMQX đi lên Kafka và đường batch rẽ vào Spark. Màu đỏ, cam và xanh có chú giải và phân biệt ba luồng. Trên mức zoom toàn trang 46%, hai hộp ghi chú và vài nhãn cạnh nhỏ hơn phần chính. Nhãn Batch path xoay dọc, sát ranh Ingestion/Processing. Legend phụ trợ dùng nét đứt, trong khi edge Checkpoint là nét liền. Các điểm trình bày này ở mức Minor. Với API và Trino, mũi tên đang biểu diễn dữ liệu trả về, còn chiều yêu cầu truy vấn được mô tả bằng chữ trong ghi chú. Có thể chú thích để người đọc không nhầm chiều.

## Throughput và storage

**500 B/event** là giả định hợp lệ để sizing ban đầu. **25 MB/s, 4,32 tỷ events/ngày và 2,16 TB/ngày** đúng. Kafka **15,12 TB logic hoặc 45,36 TB payload vật lý ở RF 3** cho 7 ngày. 60 partition chia đều khoảng 833 events/s, song chưa có phân bố key, peak hoặc năng lực broker/consumer để lập luận biên vận hành. Báo cáo sizing có thêm kịch bản độ nhạy và overhead minh họa.

Hot 30 ngày tương đương **64,80 TB nếu ghi raw**. Luồng thực tế ghi aggregate một phút nên kích thước cần tính theo số nhóm và kích thước hàng rollup. Lakehouse 730 ngày tương đương **1,5768 PB raw** và **157,68–315,36 TB** sau nén 5–10×, một bản logic. Chưa chứng minh đủ lịch sử cấp sự kiện do cạnh Spark → Lakehouse ghi chung Parquet cho cả chuyển định dạng và rollup. Một bảng raw chi tiết có thể dùng làm nguồn backfill phần đã ghi trước sự cố, nhưng không phục hồi khoảng trống mà Spark chưa commit nếu Kafka đã hết retention. [Chi tiết sizing](CAPACITY_CALCULATION.md)

## Latency

Các mốc sơ đồ 0,5 s + 1 s + 3 s tạo **budget 4,5 s** với 0,5 s biên số học. Hộp `note_assume` gọi đó là p99. Cần ghi rõ đây là budget thiết kế, chưa đo p99 đầu-cuối, và định nghĩa bắt đầu tại lúc event đủ điều kiện được thiết bị ghi nhận, kết thúc theo ACK/delivery của kênh đích đã chọn. Cần dự trù chờ gom gói ở gateway, lag và queue ở cả hai topic, lookup, window/watermark, grouping/throttle, retry và độ trễ nhà cung cấp. Đường alert phụ thuộc cửa sổ 1 phút khó đáp ứng cho sự kiện đầu cửa sổ. Giải thích rõ threshold chạy theo event hay phải chờ window. Đo thêm drop/timeout để tránh p99 đẹp vì chỉ tính thông báo đã đến. [Apache Flink – Watermarks](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/event-time/generating_watermarks/)

## Phân tích sự cố theo thiết kế

Các hàng dưới đây là walkthrough trên sơ đồ, không phải kết quả fault injection.

| Tình huống | Cơ chế thấy trên sơ đồ | Thiếu và tác động cần giải thích |
|---|---|---|
| Gateway mất kết nối | Local buffer, gom gói, MQTT/TLS. | Nêu buffer bền qua reboot, giới hạn theo thời gian/bytes, QoS, retry, thứ tự replay và cảnh báo gần đầy. Mất dữ liệu khi tràn hoặc hỏng buffer. Alert từ event-time trong lúc offline có thể trễ hơn 5 s. |
| EMQX broker lỗi | Cluster sau LB, có rate limit. | Thiếu reconnect, phiên bền/QoS, health check và ACK từ bridge sau ghi Kafka. Nếu ACK đầu vào sớm hơn điểm ghi bền hoặc hàng đợi tràn, có thể mất event. Retry có thể sinh trùng và tăng latency. |
| Kafka broker lỗi | RF 3, retention 7 ngày. | Nêu phân bố replica, `acks`/ISR và producer retry/idempotence. ACK sớm hoặc lỗi nhiều replica có thể mất dữ liệu. Thiếu ISR có thể chặn ghi và tạo backlog, ảnh hưởng SLA. |
| Flink worker lỗi | RocksDB/state, checkpoint lên S3, replay từ offset. | Cần checkpoint interval, thời gian restart dự kiến và sink idempotent/transactional theo từng đích. Replay có thể tạo alert trùng, nhận lại trễ hoặc thiếu nếu offset đã hết hạn. |
| Consumer lag tăng | Prometheus, scale partition/parallelism. | Theo dõi tuổi bản ghi cũ nhất và lag riêng Flink, Spark, notifications. Nêu ngưỡng kích hoạt, phân biệt hot key, I/O và sink chậm. Lag tăng có thể làm trễ cảnh báo và vượt thời gian giữ dữ liệu. |
| Dữ liệu trùng, sai schema hoặc đến muộn | Dedupe event_id, Schema Registry/DLQ, watermark và Spark backfill. | Thiếu phạm vi duy nhất của ID, TTL dedupe, schema compatibility, mốc allowed lateness, cách reprocess DLQ và policy đối với alert đến muộn. Trùng có thể đếm/gửi lặp, dữ liệu muộn có thể bị loại khỏi dashboard hoặc bắn cảnh báo hết hạn. |
| Spark batch gián đoạn | Đọc từ offset, backfill Kafka hoặc Lakehouse. | Nêu checkpoint của batch/micro-batch, cách gắn offset với commit Iceberg, ghi idempotent và ưu tiên catch-up. Historical freshness giảm. Retention hết trước khi catch-up có thể mất đoạn raw chưa ghi. |
| Lakehouse, catalog hoặc Hot Storage không khả dụng | Lakehouse được dùng cho lịch sử, hot store cho dashboard. Chưa nêu fallback. | Lakehouse/catalog lỗi có thể chặn Spark và Trino, hot store lỗi làm dashboard stale. Nếu sink hot cùng job gây backpressure, có thể chậm cả alert. Nêu cô lập nhánh, queue/retry, đối soát offset và phương án khôi phục catalog, dữ liệu. |
| Notification Service gửi thất bại | Dedupe, grouping/throttle, retry backoff. | Nêu alert ID, trạng thái pending/sent/failed, giới hạn retry, dlq/fallback và mốc delivery. Backoff có thể vượt 5 giây, ACK không rõ có thể gửi trùng hoặc mất cảnh báo. |
| Sự cố dài hơn retention | Ghi chú cho phép backfill Kafka hoặc Lakehouse. | Kafka hết các offset cũ. Chỉ có thể backfill từ lịch sử raw đã ghi hoặc buffer/archive còn tồn tại. Cần nêu cách phát hiện lỗ hổng offset, phương án phục hồi hoặc chấp nhận mức mất dữ liệu. |

Nguồn xác nhận giới hạn của session/queue, ACK/ISR, checkpoint và offset đã hết hạn. [EMQX – MQTT Durable Sessions](https://docs.emqx.com/en/emqx/latest/guides/durability/durability_introduction.html), [Kafka – Broker configs](https://kafka.apache.org/41/configuration/broker-configs/), [Flink – Fault Tolerance](https://nightlies.apache.org/flink/flink-docs-stable/docs/learn-flink/fault_tolerance/), [Spark – Kafka integration](https://spark.apache.org/docs/3.5.8/structured-streaming-kafka-integration.html)

## Công nghệ, bảo mật và monitoring

- EMQX và Kafka có vai trò khác nhau: EMQX quản lý kết nối MQTT ở edge, Kafka tách producer khỏi consumers và cung cấp log recent replay. Flink thích hợp với xử lý state theo event-time, Spark phù hợp compaction, rollup và backfill. Cần tác giả giải thích vì sao bài này cần cả Flink và Spark, và chỉ rõ ranh giới trách nhiệm.
- Iceberg quản lý bảng và metadata trên object storage. Trino/Spark SQL dùng truy vấn lịch sử. ClickHouse phù hợp truy vấn aggregate cho dashboard, còn TimescaleDB có thể là lựa chọn khác nếu workload và vận hành ưu tiên PostgreSQL. Nên chốt lựa chọn chính và lý do, mức freshness của Redis, cách tránh nhầm Grafana dashboard với điểm kết thúc alert. [Trino – Iceberg connector](https://trino.io/docs/current/connector/iceberg.html), [ClickHouse – TTL](https://clickhouse.com/docs/concepts/features/operations/delete/ttl)
- Sơ đồ đã ghi TLS/mTLS, RBAC, encryption at-rest/in-transit và quan sát bằng Prometheus/Grafana/OpenTelemetry. Thiếu mapping đường truyền và principal cụ thể ở mức thiết kế, ví dụ xác thực device, ACL Kafka giữa bridge/producer/consumers, quyền service account tới Iceberg/catalog và xác thực API/BI. Với QA bổ sung, ghi cách quản lý chứng thư, secrets, KMS, audit log, data access theo vai trò và ngưỡng queue age/drop/consumer lag. Đây là các đề xuất thiết kế, chưa xác minh cấu hình triển khai.

## Phản hồi gửi thành viên 5

| ID | Mức độ | Nội dung cần xử lý |
|---|---|---|
| EX3-01 | Major | Bổ sung thuyết minh trong `report/exercise_03/`. Giải thích input/output sáu tầng, lựa chọn chính và phương án thay thế, kết nối EMQX–Kafka và điểm validation. |
| EX3-02 | Major | Chốt giả định 500 B, peak, key, skew và số broker/failure domain ở mức thiết kế. Ghi 45,36 TB Kafka RF 3 và các khoản overhead, dự phòng. |
| EX3-03 | Major | Sửa cách diễn giải p99, định nghĩa t₀/t₁ và bổ sung budget cho queue/window/watermark và gửi cảnh báo. Xác định nhánh threshold so với nhánh aggregate. |
| EX3-04 | Major | Xác định dữ liệu lịch sử cấp event và rollup riêng, tính hot theo luồng 1 phút, mô tả TTL/lifecycle, truy vấn cắt 30 ngày và giới hạn backfill. |
| EX3-05 | Major | Hoàn thiện failure matrix, nhất là buffer/ACK, broker, sink không khả dụng và vượt Kafka retention. Nêu hậu quả mất dữ liệu, trùng hoặc vi phạm SLA. |
| EX3-06 | Minor | Làm rõ chú giải Checkpoint, nhãn Batch path và chiều truy vấn. |
| EX3-07 | Suggestion | Gắn authentication, quyền truy cập và telemetry monitor vào ranh giới dịch vụ. Nêu kế hoạch xác minh sau này nếu phạm vi chuyển sang triển khai. |

Nghiệm thu lại bằng sơ đồ và thuyết minh sau khi xử lý EX3-01 đến EX3-05. [Ma trận test](TEST_CASES.md), [Kết quả và cách tái hiện](TEST_RESULTS.md)
