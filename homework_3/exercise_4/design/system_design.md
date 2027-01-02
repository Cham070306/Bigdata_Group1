# Khi nào giao dịch thứ năm cần phát cảnh báo?

**Bản tham khảo do AI soạn để thảo luận · Homework 3, Exercise 4**

Đề bài đặt mục tiêu 200.000 giao dịch/giây và cảnh báo dưới 2 giây. Các thông số bên dưới là giả định để kiểm tra tính khả thi. Chưa có số đo từ cụm Kafka hay hệ thống thanh toán.

## 1. Quy tắc và cách đo

Giả sử một tài khoản phát sinh **ít nhất 5 lần thanh toán khác nhau trong 60 giây**. Mỗi giao dịch kết thúc một khoảng đủ điều kiện tạo một cảnh báo cho giao dịch đó. Giao dịch thứ sáu có thể tạo cảnh báo riêng. Ngưỡng này chỉ minh họa cách xử lý trạng thái, chưa được đánh giá về khả năng nhận diện gian lận. Cảnh báo đưa vào hàng đợi xem xét, không tự động chặn tiền.

Mỗi sự kiện mang `payment_id` cố định qua các lần gửi lại, `account_id` đã mã hóa định danh, thời điểm phát sinh `event_time` và thời điểm cổng nhận `ingest_time`. Giả sử mỗi ID thanh toán chỉ có một tài khoản và một sự kiện nghiệp vụ bất biến. Không gửi số thẻ thô.

**Bắt đầu** khi cổng nhận sự kiện cuối cùng cần để xác định cảnh báo. **Kết thúc** khi hộp thư của bộ phận giám sát ghi bền vững cảnh báo. Gắn cùng mã truy vết ở hai đầu và đồng bộ đồng hồ. Đo riêng độ trễ từ lúc giao dịch phát sinh để thấy phần trễ trước cổng. Nếu sự kiện đến cổng sau 3 giây thì không thể đáp ứng mốc 2 giây tính từ lúc phát sinh. Cần thống nhất mốc này với bên ra đề.

![Luồng dữ liệu và phục hồi](../diagrams/system_architecture.svg)

## 2. Tám quyết định thiết kế

| Thành phần | Lựa chọn và lý do | Đánh đổi và giới hạn |
| --- | --- | --- |
| Khóa phân vùng | Dùng `account_id` để gom cả hai thẻ của cùng tài khoản vào một bộ đếm. Giữ nguyên bộ phân vùng và số partition trong thời gian xử lý. | Kafka giữ thứ tự ghi trong partition. Sự kiện vẫn có thể đến trái thứ tự thời gian phát sinh. Một tài khoản quá nóng có thể làm nghẽn cả partition. |
| Số partition | Chọn thử 64 cho `payments` theo phép tính bên dưới. Với `alerts`, giả sử 1% giao dịch sinh cảnh báo, thử 8 partition theo `alert_id`. | Nhiều partition làm tăng số bản sao, chi phí quản lý và phục hồi. Đổi số partition có thể chuyển khóa sang nơi khác, cần kế hoạch di chuyển trạng thái. |
| Replication | RF = 3 trên ba vùng lỗi cho hai topic và changelog. Đặt cùng mức bảo vệ cho log giao dịch và offset nội bộ. | Ba bản sao tốn dung lượng và lưu lượng liên vùng. Phải kiểm tra cách đặt bản sao thật sự, không suy ra từ RF. |
| ACK | Producer bật idempotence, `acks=all`, `min.insync.replicas=2` tại topic. Nếu ISR có ba bản sao thì chờ cả ba. Nếu còn hai thì chờ hai. | Khi dưới hai, từ chối ghi. Cổng giữ ID và thử lại có giới hạn, không trả thành công giả. Chờ bản sao chậm có thể vượt ngân sách. |
| Consumer groups | Kafka Streams dùng `fraud-v1` đọc payments. Nhóm `delivery-v1` đọc alerts với `read_committed`. Nhóm `audit-v1` đọc payments và late-flags với `read_committed` để đối soát độc lập. | Mỗi nhóm nhận luồng riêng, tăng băng thông đọc. Trong một nhóm đọc trực tiếp, thêm consumer vượt số partition sẽ không tăng số consumer đang nhận việc. |
| Checkpoint | Kafka Streams dùng `exactly_once_v2`, đặt `commit.interval.ms=100`. Gắn offset đầu vào, changelog trạng thái và output trong giao dịch Kafka. | Commit thường xuyên tăng chi phí. Khoảng 100 ms là cấu hình, không phải trần thời gian. Khi khởi động lại có thể phải đọc lại changelog. |
| Dữ liệu trễ | Đánh giá ngay khi nhận đủ bằng chứng, cho phép cập nhật lịch sử trong 5 phút. | Chờ đủ 5 phút mới phát sẽ vi phạm yêu cầu. Đánh giá sớm có thể cần cảnh báo bổ sung khi dữ liệu về trễ. |
| Dữ liệu trùng | Lọc `payment_id` trước khi đếm, chống trùng lần nữa bằng khóa duy nhất `alert_id` ở hộp thư. | Tốn trạng thái và chỉ bảo vệ trong kỳ lưu ID. Giao dịch Kafka không tự bao trùm việc ghi vào cơ sở dữ liệu ngoài. |

## 3. Kiểm tra công suất dự kiến

Giả sử mỗi giao dịch tạo một bản ghi 1.000 byte, tải liên tục và phân bố tương đối đều. Cộng 25% tải dự phòng cho phép tính. Các mức xử lý dưới đây là **đầu vào giả định**, cần đo lại với cùng kích thước bản ghi, cấu hình sao chép và quy tắc thật.

| Phép tính | Kết quả | Cách đọc |
| --- | ---: | --- |
| 200.000 × 1,25 | 250.000 bản ghi/s | Tải dùng để lập kế hoạch |
| 250.000 / 4.000, làm tròn lên | 63 partition | Giả sử mỗi partition xử lý bền vững 4.000 bản ghi/s, chọn 64 |
| 64 × 4.000 | 256.000 bản ghi/s | Trần tính theo giả định tải đều. Nếu chỉ đạt 2.000 thì cần 125 partition |
| 64 / 32 | 2 partition/luồng | Thử 32 luồng đọc trên 8 máy, 4 luồng/máy. Cần 7.812,5 bản ghi/s mỗi luồng ở tải thiết kế |
| 250.000 × 1% / 8 | 312,5 cảnh báo/s mỗi partition | Thử 8 consumer giao cảnh báo, giả sử mỗi consumer và phần ghi tương ứng đạt 500/s. Nếu tỷ lệ lên 2% thì 5.000/s vượt tổng 4.000/s |
| 200.000 × 1.000 | 200 MB/s | Payload đầu vào ở tải đề bài, chưa tính giao thức |
| 200 × 3 | 600 MB/s | Tổng ghi thô trên ba bản sao, chưa gồm changelog, đọc, nén và chỉ mục |

Ở 200.000/s, một partition trung bình nhận 3.125/s. Nếu partition nóng nhận gấp đôi, 6.250/s sẽ vượt 4.000/s dù tổng công suất tính toán còn dư. Đo tốc độ và tuổi bản ghi chờ theo từng partition. Nếu một tài khoản chiếm phần lớn lưu lượng, cân nhắc tuyến xử lý riêng. Chia ngẫu nhiên tài khoản ra nhiều nơi sẽ làm sai bộ đếm nếu thiếu bước gộp.

**Khi mất một máy xử lý**, còn 28 luồng cho 64 partition. Một số luồng phải xử lý 3 partition, tức khoảng 9.375/s ở tải đề bài nếu chia đều. Cần đo năng lực từng luồng ở mức này, gồm cả thời gian chuyển quyền và nạp trạng thái. Tăng số bản sao Kafka không tự tăng công suất xử lý.

**Khi mất một broker**, nếu ba bản sao đang đồng bộ và nằm trên các máy khác nhau, hai bản sao còn lại đủ đáp ứng mức ISR tối thiểu sau khi có leader. Điều này giả định cụm điều khiển còn quorum. Nếu trước sự cố chỉ có hai bản sao đồng bộ và mất một trong hai, producer phải chờ hoặc báo lỗi. Theo dõi tuổi bản ghi chờ để phát hiện nguy cơ vượt hạn trong lúc phục hồi.

## 4. Ngân sách độ trễ

![Giao dịch đủ điều kiện và lần gửi lại](../diagrams/sequence_diagram.svg)

| Chặng trên đường cảnh báo | Ngân sách giả định |
| --- | ---: |
| Cổng kiểm tra sự kiện | 100 ms |
| Ghi payments và chờ ACK | 200 ms |
| Chờ đọc và xếp hàng | 250 ms |
| Tra trạng thái, lọc trùng và tính quy tắc | 300 ms |
| Ghi alerts và hoàn tất giao dịch Kafka | 250 ms |
| Đọc alerts và ghi hộp thư | 400 ms |
| **Tổng** | **1.500 ms** |

Còn 500 ms tới ranh giới 2.000 ms. Dùng hết phần này sẽ chạm mốc và vi phạm điều kiện **dưới** 2 giây. ACK của payments chỉ cho biết Kafka đã nhận bản ghi. Không dùng ACK làm thời điểm kết thúc cảnh báo.

Thử tải cần ghi p50, p95, p99, cực đại, số cảnh báo thiếu và tỷ lệ có độ trễ từ 2.000 ms trở lên. Kiểm tra cả thời gian khôi phục. Nếu đề yêu cầu mọi cảnh báo dưới 2 giây thì chỉ một lần vượt cũng là vi phạm, kể cả khi p99 đạt. Ngân sách không chứng minh được cam kết này.

## 5. Sự kiện trễ, trùng và phục hồi

**Ví dụ thời gian sự kiện.** Cùng tài khoản, bốn mã khác nhau đến theo thứ tự 12:00:00, 12:00:10, 12:00:30 và 12:00:40. Đến 12:00:45, cổng mới nhận mã có thời gian 12:00:20. Sau khi chèn vào lịch sử, khoảng kết thúc lúc 12:00:40 có đủ năm mã. Phát cảnh báo cho giao dịch lúc 12:00:40, gắn cờ bổ sung. Nếu chỉ xét khoảng kết thúc lúc 12:00:20 thì sẽ bỏ sót.

- Với mỗi tài khoản, dùng mốc thời gian sự kiện lớn nhất đã thấy. Kiểm tra timestamp bất thường trước khi cập nhật mốc. Nếu trễ không quá 5 phút, xét lại các giao dịch kết thúc từ thời điểm mã mới đến trước 60 giây sau đó. Với mỗi điểm kết thúc t, đếm mã khác nhau trong (t − 60 giây, t]. Giữ lịch sử ít nhất 6 phút để bao phủ cả khoảng nhìn lại.
- Muộn hơn 5 phút thì ghi ID và lý do vào topic phụ `late-flags` trong cùng giao dịch Kafka, dùng cùng chính sách sao chép với payments. Nhóm audit đọc cả payments và late-flags, ghép theo ID để đối soát. Đếm riêng trường hợp không đáp ứng thời hạn. Có thể phải mở vụ việc bổ sung.
- Giả sử cổng chỉ retry trong 10 phút. Giữ ID đã xử lý 15 phút theo thời gian nhận, lưu cùng trạng thái có changelog. Ở 200.000/s, tối đa khoảng 180 triệu ID trong kỳ với lưu lượng đều. Chỉ riêng 16 byte/ID đã cần 2,88 GB trước chi phí chỉ mục, bản sao và lịch sử. Cần kiểm tra dung lượng đĩa, tốc độ dọn trạng thái và khả năng phục hồi. Bản gửi lại quá hạn cần đối soát với sổ giao dịch.
- Đặt `alert_id` theo bộ (phiên bản quy tắc, tài khoản, ID giao dịch kết thúc). Hộp thư đặt ràng buộc duy nhất cho bộ này, giữ ít nhất bằng thời hạn replay cho phép. Nhóm delivery chỉ xác nhận offset sau khi ghi bền vững hoặc xác nhận ID đã tồn tại. Nếu tiến trình dừng giữa hai bước, lần đọc lại không tạo thêm dòng. Nếu cần gửi SMS, nhà cung cấp cũng phải hỗ trợ chống trùng hoặc chấp nhận rủi ro gửi lặp.

**Khôi phục.** Nếu bộ xử lý dừng trước commit, consumer đọc dữ liệu đã commit không nhìn thấy cảnh báo dang dở. Khi nhận lại task, Kafka Streams phục hồi trạng thái từ changelog đã commit và đọc tiếp từ offset đã commit. Giữ input đủ lâu để vượt thời gian ngừng và xử lý backlog. Nếu thiếu bản sao đồng bộ, ưu tiên giữ dữ liệu và ghi nhận nguy cơ trễ. Không giả định thời gian phục hồi luôn dưới 2 giây.

## 6. Tự phản biện trước khi chốt thiết kế

| Tình huống cần thử | Dấu hiệu cần kiểm tra |
| --- | --- |
| Tải đều, tải nóng và tăng tỷ lệ cảnh báo | Throughput đầu ra, lag từng partition, thời gian ghi hộp thư, tỷ lệ vượt hạn |
| Mất broker hoặc máy xử lý | ISR, số lần retry, thời gian rebalance và phục hồi, số cảnh báo mất/trùng |
| Gửi lại cùng ID trước và sau khi ghi hộp thư | Một lần đếm cho mỗi payment và một dòng cho mỗi alert trong phạm vi chính sách |
| Gửi trễ đúng 5 phút và hơn 5 phút | Trường hợp đầu cập nhật lịch sử, trường hợp sau có bản ghi đối soát |

**Kết luận có điều kiện.** Cấu hình 64 partition có thể là điểm bắt đầu thử tải nếu đạt 4.000 bản ghi/s mỗi partition. Hai rủi ro cần đo trước là tải lệch theo tài khoản và tốc độ ghi hộp thư khi tỷ lệ cảnh báo tăng. Chưa đủ bằng chứng để kết luận đạt đồng thời hai mục tiêu.

## Nguồn đối chiếu

- [Đề và phạm vi nhóm](https://github.com/Cham070306/Bigdata_Group1/blob/main/homework_3/README.md#exercise-04--fraud-detection-system-design), Lecture 04, slide 35.
- [Kafka Producer Configs](https://kafka.apache.org/41/configuration/producer-configs/) và [Topic Configs](https://kafka.apache.org/41/configuration/topic-configs/) cho ACK, idempotence và ISR.
- [Kafka Streams Architecture](https://kafka.apache.org/41/streams/architecture/) và [Configuring a Streams Application](https://kafka.apache.org/41/streams/developer-guide/config-streams/) cho task, changelog và giao dịch. Kafka 4.1 là phiên bản tài liệu tham khảo. Các ngưỡng tính toán do bài mẫu giả định.
