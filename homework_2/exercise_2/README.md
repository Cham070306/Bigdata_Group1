# Exercise 2 · Failure Scenario

[Homework 2](../README.md) · Nhánh `exercise_2` · Thư mục `homework_2/exercise_2/`

## Yêu cầu đề bài (tóm tắt)

Vẽ hai sequence diagram cho các tình huống trong đề và phân tích khả năng retry an toàn khi dùng idempotency key.

## Mục tiêu

Làm rõ điều mỗi bên quan sát được khi xảy ra lỗi và cơ sở để đánh giá một lần gửi lại yêu cầu.

## Phạm vi

Trình bày từng tình huống theo Task Specification 02. Giữ cả hai sơ đồ và phần phân tích trong thư mục bài này.

## Yêu cầu kỹ thuật

Dùng nhãn tiếng Anh nhất quán cho các bên và thông điệp. Thể hiện thứ tự thời gian, vị trí xảy ra lỗi và các lần gửi yêu cầu theo từng kịch bản.

## Sản phẩm cần nộp

Hai sơ đồ tuần tự có chú thích và phần phân tích safe retry có tham chiếu đến các bước trên sơ đồ.

## Checklist nghiệm thu

- [ ] Có đủ hai sơ đồ khớp với các tình huống trong đề.
- [ ] Đọc được thứ tự thông điệp và điểm lỗi trên mỗi sơ đồ.
- [ ] Phân tích nêu rõ giả định, vai trò của idempotency key và điều kiện retry an toàn.

## Phần thành viên tự hoàn thành

### Scenario 1

Chèn sơ đồ thứ nhất và mô tả trạng thái các bên tại điểm lỗi.

### Scenario 2

Chèn sơ đồ thứ hai và mô tả các thông điệp liên quan.

### Safe retry

Đối chiếu hai diễn biến và giải thích lập luận bằng các bước cụ thể.

## Tài liệu bắt buộc

- Đề gốc Homework 2, Exercise 2.
- Task Specification 02 — Failure Scenario.
