# Exercise 1 — Workload Assessment for NYC Taxi Trip Data

Thành viên 2 khảo sát dataset và đánh giá workload theo Exercise 1 ở slide 53. Dataset là bản ghi chuyến đi NYC Yellow Taxi tháng 01/2025, định dạng Parquet, có thông tin như thời điểm đón và trả khách, quãng đường và cước phí. [Nguồn NYC TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

## Chuẩn bị và chạy

Thiết lập môi trường theo [README tổng](../README.md). Dataset đã có trên máy Leader. Trên máy mới, tải [NYC Yellow Taxi tháng 01/2025](https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet) và lưu vào `exercise_01/data/yellow_tripdata_2025-01.parquet`. Từ thư mục gốc, có thể tải nếu chưa có file:

```bash
test -f exercise_01/data/yellow_tripdata_2025-01.parquet ||
  curl --fail --location --output exercise_01/data/yellow_tripdata_2025-01.parquet \
    https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet
```

Sau khi Thành viên 2 hoàn thiện [explore_data.py](explore_data.py), chạy từ thư mục gốc:

```bash
python exercise_01/explore_data.py
```

## Checklist

- [ ] Khảo sát schema, cột và kiểu dữ liệu. Đo số bản ghi và dung lượng file trên đĩa, kèm đơn vị.
- [ ] Phân tích **Volume, Velocity, Variety, Veracity, Value** dựa trên dữ liệu quan sát được và kịch bản sử dụng đã nêu.
- [ ] Mô tả **Access Patterns**, gồm các thao tác truy cập chính và tần suất dự kiến.
- [ ] Mô tả **Mutability**, gồm cách dữ liệu được bổ sung, cập nhật hoặc xóa trong kịch bản.
- [ ] Nêu **SLA** của workload, kèm chỉ số, ngưỡng và căn cứ.
- [ ] Đánh dấu rõ số đo thực tế, số liệu từ nguồn tham khảo và thông số giả định. Nêu cách ước tính nếu ngoại suy từ một tháng.
- [ ] Kết luận có cần xử lý phân tán hay không, dựa trên quy mô, kiểu truy cập, SLA và giả định đã trình bày.

## Bàn giao và nghiệm thu

Bàn giao `explore_data.py`, nội dung phân tích và minh chứng chạy trong [report/exercise_01/](../report/exercise_01/). Leader chạy lại từ thư mục gốc với đúng dataset, đối chiếu schema, số bản ghi và dung lượng, rồi kiểm tra đủ 5V, Access Patterns, Mutability, SLA và lập luận về xử lý phân tán.
