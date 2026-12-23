# Exercise 1 — Workload Assessment for NYC Taxi Trip Data

Thành viên 2 khảo sát dataset và đánh giá workload theo Exercise 1 ở slide 53. Dataset là bản ghi chuyến đi NYC Yellow Taxi tháng 01/2025, định dạng Parquet, có thông tin như thời điểm đón và trả khách, quãng đường và cước phí. [Nguồn NYC TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

## Chuẩn bị và chạy

Thiết lập môi trường theo [README tổng](../README.md). Dataset đã có trên máy Leader. Trên máy mới, tải [NYC Yellow Taxi tháng 01/2025](https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet) và lưu vào `exercise_01/data/yellow_tripdata_2025-01.parquet`. Từ thư mục gốc, có thể tải nếu chưa có file:

```bash
test -f exercise_01/data/yellow_tripdata_2025-01.parquet ||
  curl --fail --location --output exercise_01/data/yellow_tripdata_2025-01.parquet \
    https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet
```

Dùng JDK 17 (đặt JAVA_HOME), Python 3.12. Tại thư mục gốc tạo môi trường bằng `python3.12 -m venv .venv` (Windows dùng `py -3.12 -m venv .venv`). Kích hoạt bằng `source .venv/bin/activate` hoặc `.venv\Scripts\Activate.ps1` trong PowerShell. Có thể dùng liên kết tải ở trên cho Windows.

```bash
python -m pip install -r requirements.txt
python -m compileall -q exercise_01
python exercise_01/explore_data.py
python exercise_01/benchmark_workload.py
python exercise_01/figures.py
```

Spark local cần mở cổng nội bộ. Khi gặp lỗi phân giải hostname, đặt `export SPARK_LOCAL_IP=127.0.0.1` hoặc `$env:SPARK_LOCAL_IP="127.0.0.1"`. Chạy tuần tự lúc máy ít tải. Không cần thư viện vẽ.

Mỗi bước lần lượt thay thế output.txt (JSON), benchmark_results.csv (giây) và bảy SVG trong [thư mục kết quả](../report/exercise_01/). Sao lưu trước khi muốn so sánh hai lần chạy. [Báo cáo](../report/exercise_01/workload_assessment.md) ghi lại lần đo bàn giao, cần cập nhật bảng thủ công nếu thay đầu vào hoặc máy. Đối chiếu tổng theo ngày và giờ với january, kiểm tra min/median/max từ run2–run6. Giữ Parquet ngoài Git.
