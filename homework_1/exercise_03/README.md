# Exercise 3 — Big Data Architecture for IoT

Thành viên 5 đề xuất kiến trúc trên sơ đồ theo Exercise 3 ở slide 53. Phạm vi bài tập gồm thiết kế và giải thích.

| Chỉ tiêu | Yêu cầu |
| --- | --- |
| Throughput đầu vào | 50.000 events/giây |
| Độ trễ cảnh báo | Dưới 5 giây |
| Dữ liệu lịch sử | Lưu trong 2 năm |

## Checklist

- [ ] Nghiên cứu **Sources, Ingestion, Storage, Processing, Serving và Consumption**. Nêu vai trò và dữ liệu vào, ra của từng tầng.
- [ ] Vẽ luồng dữ liệu giữa các tầng. Chỉ rõ đường đi của cảnh báo và luồng lưu, truy xuất dữ liệu lịch sử.
- [ ] Giải thích lý do chọn công nghệ cho từng tầng.
- [ ] Mô tả cách mở rộng và cách xử lý khi một thành phần gặp sự cố.
- [ ] Lập luận cách kiến trúc đáp ứng từng chỉ tiêu. Ghi rõ các giả định dùng để ước tính throughput, độ trễ và dung lượng lưu trữ.

## Bàn giao và nghiệm thu

Đặt sơ đồ có thể chỉnh sửa bằng Draw.io (`.drawio`) tại [diagrams/](diagrams/) và nội dung giải thích tại [report/exercise_03/](../report/exercise_03/). Leader mở được sơ đồ, đọc được luồng dữ liệu và đối chiếu được vai trò, lựa chọn công nghệ, khả năng mở rộng, phương án xử lý sự cố và lập luận cho cả ba chỉ tiêu.
