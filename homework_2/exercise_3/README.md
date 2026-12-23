# Exercise 3 · Consistent Hashing

[Homework 2](../README.md) · Nhánh `exercise_3` · Thư mục `homework_2/exercise_3/`

## Yêu cầu đề bài (tóm tắt)

Triển khai Listing 2.1 và chạy thí nghiệm với 10.000 khóa ở ba cấu hình 1, 8 và 64 virtual nodes. Xuất các tệp CSV, vẽ hai biểu đồ, kiểm thử và phân tích.

## Mục tiêu

So sánh các cấu hình bằng các chỉ số được yêu cầu trong Task Specification 03.

## Phạm vi

Đặt phần cài đặt trong `hash_ring.py`, thí nghiệm trong `experiment.py`, biểu đồ trong `visualization.py` và kiểm thử trong `test_hash_ring.py`.

## Yêu cầu kỹ thuật

Dùng Python 3.10+, thư viện chuẩn, Matplotlib và Pytest. Ghi cách tạo tập khóa và các tham số để người khác có thể lặp lại phép so sánh. Ghi nhãn trục và đơn vị phù hợp.

## Sản phẩm cần nộp

Bốn tệp Python đã hoàn thiện, các tệp CSV, hai biểu đồ từ dữ liệu thực chạy và phần phân tích.

## Checklist nghiệm thu

- [ ] Đối chiếu phần cài đặt với Listing 2.1.
- [ ] Mỗi cấu hình 1, 8 và 64 virtual nodes được chạy với 10.000 khóa.
- [ ] Xác định được CSV và cột dữ liệu dùng cho từng biểu đồ.
- [ ] Có đủ hai biểu đồ, kết quả kiểm thử thực tế và phân tích dựa trên số liệu.

## Phần thành viên tự hoàn thành

### Cài đặt và kiểm thử

Ghi nguồn Listing 2.1, cách đối chiếu và kết quả kiểm thử.

### Thí nghiệm

Ghi các tham số, lệnh tái lập và liên kết đến từng CSV.

### Biểu đồ và phân tích

Chèn hai biểu đồ và giải thích các khác biệt quan sát được.

## Tài liệu bắt buộc

- Đề gốc Homework 2, Exercise 3.
- Task Specification 03 — Consistent Hashing.
- Listing 2.1 trong tài liệu học phần được đề bài chỉ định.
