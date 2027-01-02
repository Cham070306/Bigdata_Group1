# Homework 3 · Exercise 4 · Phát hiện gian lận thanh toán

**Bản tham khảo do AI soạn để thảo luận, chưa phải bài nộp của thành viên.** Xem [quy định của nhóm](../README.md#academic-integrity).

[Đề bài](../README.md#exercise-04--fraud-detection-system-design) đặt mục tiêu **200.000 giao dịch/giây** và **cảnh báo dưới 2 giây**. Phương án minh họa dùng Kafka Streams để đếm các giao dịch khác nhau của cùng tài khoản trong 60 giây. Chưa chạy thử tải.

| Nội dung | Giả định cần kiểm chứng |
| --- | --- |
| Công suất | 64 partition × 4.000 giao dịch/giây nếu tải đều. Một partition nóng vẫn có thể quá tải. |
| Độ trễ | Dự trù 1.500 ms từ khi cổng nhận đủ bằng chứng tới khi hộp thư ghi bền vững cảnh báo. |
| Phục hồi | Kiểm tra phát lại khi đã ghi cảnh báo nhưng chưa commit offset. |

[Mở bản Draw.io gồm hai trang](diagrams/HW3_Fraud_Detection.drawio) · [Phân tích thiết kế](design/system_design.md)

## Cách đọc

1. Xem [phân tích thiết kế](design/system_design.md). Bắt đầu bằng câu hỏi vì sao cần gom các giao dịch của cùng một tài khoản.
2. Lần theo đường màu xanh từ cổng nhận đến hộp thư. Đường nét đứt dẫn đến luồng đối soát độc lập. RF là số bản sao, ISR là tập bản sao đang theo kịp bản chính.
3. Đọc phần màu cam ở sơ đồ thứ hai để hiểu vì sao đọc lại cùng một bản ghi vẫn chỉ tạo một hàng trong hộp thư.
4. Tự thay một giả định, chẳng hạn giảm năng lực mỗi partition xuống 2.000 giao dịch/giây, rồi tính xem thành phần nào cần mở rộng.

## Kiến trúc tổng thể

![Kiến trúc](diagrams/system_architecture.svg)

[Mở bản SVG](diagrams/system_architecture.svg) · Trang 01 trong bản Draw.io

## Trình tự phát và gửi lại cảnh báo

![Trình tự xử lý](diagrams/sequence_diagram.svg)

[Mở bản SVG](diagrams/sequence_diagram.svg) · Trang 02 trong bản Draw.io

Để chỉnh sửa, mở tệp .drawio bằng diagrams.net. Các hình và nhãn là đối tượng riêng. Nếu thay đổi bố cục, căn lại đầu mũi tên rồi xuất SVG mới.

## Ba câu hỏi tự kiểm tra

- Nếu thay khóa tài khoản bằng mã giao dịch, điều gì xảy ra với bộ đếm 60 giây?
- Vì sao 256.000 giao dịch/giây theo phép nhân chưa chứng minh được độ trễ dưới 2 giây?
- Nếu hộp thư ghi thành công nhưng phản hồi bị mất, lần thử tiếp theo cần dùng lại thông tin nào?
