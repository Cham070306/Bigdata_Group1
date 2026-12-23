# Exercise 03 — Tính lại năng lực và dung lượng

Căn cứ `main@6ce8da4`, node `note_assume` của sơ đồ và slide 53. Đơn vị thập phân: 1 MB = 10⁶ B, 1 TB = 10¹² B, 1 PB = 10¹⁵ B. Giả định 50.000 events/s liên tục, 500 B payload/event, 86.400 giây/ngày và 730 ngày để ước tính 2 năm. 500 B là giả định của sơ đồ cho JSON. Với Protobuf hoặc khi thêm key, headers và metadata, kích thước thực tế cần được xác nhận bằng mẫu đại diện, gồm trung bình và phân vị cao.

| Đại lượng | Phép tính | Kết quả |
|---|---|---:|
| Payload đầu vào | 50.000 × 500 | 25 MB/s, tương đương 200 Mb/s |
| Số bản ghi/ngày | 50.000 × 86.400 | 4,32 tỷ |
| Payload/ngày | 25 MB/s × 86.400 | 2,16 TB |
| Kafka 7 ngày, một bản | 2,16 × 7 | 15,12 TB |
| Kafka 7 ngày, RF 3 | 15,12 × 3 | **45,36 TB** |
| Hot 30 ngày nếu ghi raw, một bản | 2,16 × 30 | **64,80 TB** |
| Hot raw nén 5–10×, một bản | 64,80 / 10 đến 64,80 / 5 | 6,48–12,96 TB |
| Lakehouse raw 730 ngày, một bản | 2,16 × 730 | **1.576,80 TB = 1,5768 PB** |
| Lakehouse raw nén 5–10×, một bản | 1.576,80 / 10 đến 1.576,80 / 5 | **157,68–315,36 TB** |

## Kafka và tải đỉnh

- **60 partitions** cho trung bình **833,33 events/s/partition** và **0,4167 MB/s/partition** nếu phân bố đều. Có 180 replica assignment với RF 3. Ở trạng thái ổn định, payload ghi gộp trên các replica xấp xỉ **75 MB/s**, trong đó khoảng **50 MB/s** nhân bản giữa broker. Nếu Flink và Spark đều đọc toàn bộ topic, chúng tạo thêm khoảng **50 MB/s** gộp ở phía đọc khi cùng bắt kịp đầu vào, chưa tính replay, giao thức, TLS, nén hay topic phụ.
- RF 3 cần tối thiểu ba broker đủ chỗ đặt replica. Phân tán replica qua failure domain và nêu chính sách `acks`/ISR. Chưa có số broker triển khai, phân bố leader, disk/network hay phần năng lực để tiếp tục khi mất một node. Cấu hình đề xuất để diễn giải đánh đổi giữa tính sẵn sàng và độ bền là `acks=all`, `min.insync.replicas=2` cho topic trọng yếu. Khi ISR dưới ngưỡng, producer phải xử lý lỗi và giữ lại dữ liệu cần retry. [Apache Kafka – Producer configs](https://kafka.apache.org/42/configuration/producer-configs/), [Apache Kafka – Broker configs](https://kafka.apache.org/41/configuration/broker-configs/)
- Nếu dùng `device_id` làm key, giải thích mục tiêu thứ tự theo thiết bị và kiểm tra thiết bị phát dày, gateway replay và độ lệch giữa partitions. Thứ tự trong Kafka là thứ tự ghi trong partition. Tăng partition có thể đổi cách phân phối key và cần xem tác động tới thứ tự. Tăng Flink parallelism chỉ có ích khi nút thắt có thể chia song song. Một key nóng hoặc sink chậm cần xử lý riêng.
- Minh họa độ nhạy QA: tải đỉnh giả định 2× là **100.000 events/s, 50 MB/s**, trung bình **1.666,67 events/s/partition** nếu đều. Nếu partition nóng bằng 3× trung bình ở đỉnh, nó nhận khoảng **5.000 events/s và 2,5 MB/s** payload. Nếu đỉnh kéo dài 1 giờ/ngày, 23 giờ còn lại ở mức cơ sở, tổng là **2,25 TB/ngày** và **47,25 TB/7 ngày/RF 3**. Đây là kịch bản tính nhẩm, chưa có workload trace hoặc benchmark.
- Dung lượng 45,36 TB là baseline payload chưa nén. Phải cộng topic cảnh báo/DLQ, record overhead, segment/index, tăng trưởng và chỗ cho rebalance. Ví dụ minh họa chỉ riêng raw topic, giả sử không nén, 10% overhead và dùng tối đa 80% phần đĩa dành cho topic thì cần **62,37 TB** gộp (45,36 × 1,10 / 0,80). Cần thêm phân bổ per-broker và biên lỗi. Tỷ lệ nén Kafka phải đo riêng, không suy từ Parquet.

## Hot Storage 30 ngày

Sơ đồ có luồng `e_rec1` mang **1m agg**, nên số 64,80 TB raw và 6,48–12,96 TB sau nén chỉ áp dụng nếu lưu cùng toàn bộ payload raw, một bản. Dung lượng của luồng đang vẽ phụ thuộc số nhóm hoạt động mỗi phút, kích thước hàng tổng hợp, số chỉ số và retention thực. Công thức 30 ngày ở một bản là 30 × 1.440 × số hàng trung bình/phút × bytes/hàng. Ví dụ QA với 100.000 hàng/phút và 200 B/hàng là **0,864 TB** trước nén, index, replica và vùng đệm merge. Chưa có số liệu để chốt dung lượng hot. Cần nêu lựa chọn ClickHouse hoặc TimescaleDB cho kịch bản chính, replication, TTL và nhu cầu truy vấn chi tiết trong 30 ngày. [ClickHouse – TTL](https://clickhouse.com/docs/concepts/features/operations/delete/ttl)

## Lakehouse 2 năm

Mức 157,68–315,36 TB là dữ liệu raw ở cấp từng event, một bản logic sau nén giả định. Làm tròn thành 160–320 TB như sơ đồ là hợp lý cho mô hình này. Spark có cả chuyển JSON sang Parquet lẫn rollup, nhưng cạnh `e_hist2` chỉ ghi Parquet. Cần chỉ rõ bảng raw hoặc chuẩn hóa giữ đủ các trường cần tái dựng event hợp lệ, bảng rollup riêng, và policy cho schema-invalid/DLQ. Tính thêm snapshot, manifests/catalog, file nhỏ, compaction tạm, versioning, bản sao DR và cửa sổ chồng lấn. Nếu dùng dịch vụ S3, tách dung lượng object logic/billing khỏi phần bảo vệ do dịch vụ quản lý. Nếu tự quản MinIO, lấy hệ số vật lý theo cấu hình erasure coding hoặc replication được chọn.

`dt/region` phù hợp để cân nhắc nếu truy vấn lọc theo ngày/khu vực. Cần chỉ rõ `dt` theo event-time UTC hay ingestion-time, cách quản lý region lệch tải, kích thước file và compaction. Quản lý retention theo thời gian event bằng thao tác bảng và dọn metadata theo policy Iceberg. Tránh lifecycle xóa object còn được snapshot tham chiếu. Một số lớp lưu trữ archive cần restore trước truy vấn, vì vậy cần nêu rõ cách Trino truy cập dữ liệu 2 năm và độ trễ phục hồi dữ liệu lạnh. Nếu yêu cầu định tuyến hai store tại mốc 30 ngày, giải thích truy vấn đi qua mốc và khác biệt độ chi tiết giữa rollup hot và lịch sử. [Apache Iceberg – Maintenance](https://iceberg.apache.org/docs/nightly/maintenance/), [Trino – Iceberg connector](https://trino.io/docs/current/connector/iceberg.html), [AWS S3 – Glacier storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/glacier-storage-classes.html)

## Latency budget

Sơ đồ phân bổ **0,5 s** MQTT → Kafka, **1,0 s** Flink, **3,0 s** alert topic + service + gửi. Tổng các mức phân bổ là **4,5 s** và phần dư số học là **0,5 s**. Cần làm rõ bucket nào đã tính gom gói và queue tại gateway, chờ đọc từ Kafka, tra Device Registry, cửa sổ/watermark, group/throttle, retry và thời gian provider. Các percentile chặng không cộng được để suy ra p99 end-to-end. Các mức này là dự toán, chưa có phân phối độ trễ đo được.

Mốc QA đề xuất là **t₀** khi thiết bị ghi nhận event đủ điều kiện cảnh báo, **t₁** khi kênh đích xác nhận nhận cảnh báo theo tiêu chí bài (nếu chỉ có provider ACK, ghi rõ đó là mốc trung gian và theo dõi delivery riêng khi có). Cần quy ước clock sync hoặc cách đo sai lệch, correlation ID, mẫu sự kiện đủ điều kiện, timeout và drop. Đo độ trễ bình thường và báo riêng ảnh hưởng khi offline, replay hoặc provider lỗi. Alert theo threshold tức thời cần được mô tả tách khỏi window 1 phút dùng cho dashboard. Nếu nghiệp vụ dùng cửa sổ 1 giây để ra alert thì thời gian chờ cửa sổ, watermark và idle partitions phải nằm trong budget. [Apache Flink – Watermarks](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/event-time/generating_watermarks/)
