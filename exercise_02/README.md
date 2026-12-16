# Exercise 2 — PySpark Vehicle Telemetry

Tái hiện Listing 1.1 theo slide 41–46 của `BigData_Lecture01.pdf` và thực hiện hai chức năng mở rộng được giao ở slide 53. Listing 1.1 đọc Parquet, kiểm tra `vehicle_id` khác null, `speed_kmh` trong 0–250 và `battery_soc` trong 0–100, sau đó tổng hợp tốc độ trung bình, tốc độ tối đa, pin thấp nhất và số bản ghi theo phương tiện.

## Dữ liệu và chuyển đổi

[telemetry.csv](data/telemetry.csv) chứa `vehicle_id`, `event_time`, `speed_kmh` và `battery_soc`. Bản ghi tốc độ âm và pin trên 100% là dữ liệu kiểm thử có chủ đích. Giữ nguyên CSV và mọi bản ghi khi chuyển định dạng. Áp dụng quy tắc kiểm tra của Listing 1.1 ở bước xử lý sau khi đọc Parquet.

Mốc thời gian của mẫu được ghi theo UTC. Đặt `spark.sql.session.timeZone` là `UTC` khi đọc timestamp và khi chạy cả ba chương trình. Hai thành viên dùng chung dữ liệu, quy tắc kiểm tra và cách hiểu ngày UTC.

Cài môi trường theo [README tổng](../README.md). Nếu máy đã có `exercise_02/data/telemetry/`, dùng bản sẵn có và đối chiếu với CSV. Nếu chưa có, chạy từ thư mục gốc:

```bash
python - <<'PY'
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder.master("local[2]")
    .appName("PrepareVehicleTelemetry")
    .config("spark.sql.session.timeZone", "UTC")
    .getOrCreate()
)
try:
    telemetry = (
        spark.read.option("header", True)
        .option("timestampFormat", "yyyy-MM-dd HH:mm:ss")
        .schema("vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE")
        .csv("exercise_02/data/telemetry.csv")
    )
    telemetry.write.mode("errorifexists").parquet("exercise_02/data/telemetry")
finally:
    spark.stop()
PY
```

Kiểm tra schema và số dòng của CSV và Parquet. Xác nhận các bản ghi ngoài miền giá trị vẫn có trong Parquet. Chế độ `errorifexists` bảo vệ đầu ra đã có trên máy.

## Chạy chương trình

Các file Python đang chờ thành viên triển khai. Sau khi hoàn thiện, chạy từ thư mục gốc:

```bash
python exercise_02/telemetry_base.py
python exercise_02/daily_count.py
python exercise_02/low_battery.py
```

Cả ba chương trình dùng Parquet tại `exercise_02/data/telemetry/`. Thành viên 3 và 4 thống nhất cách dùng phần xử lý chung trước khi chỉnh sửa các file liên quan.

## Thành viên 3 — Data Preparation & Daily Count

- [ ] Đọc Listing 1.1, kiểm tra CSV, schema và dữ liệu Parquet.
- [ ] Hoàn thiện `telemetry_base.py` theo Listing 1.1 và đối chiếu bốn chỉ số với ví dụ trong bài giảng.
- [ ] Hoàn thiện `daily_count.py` để đếm số bản ghi hợp lệ theo ngày UTC.
- [ ] Bàn giao mã nguồn, giải thích cách xử lý và kết quả chạy cho cả chương trình gốc và Daily Count.

**Nghiệm thu.** Chương trình gốc cho đủ bốn chỉ số và khớp ví dụ bài giảng. Daily Count dùng dữ liệu hợp lệ, gom đúng ngày UTC và có lệnh tái hiện kết quả. CSV và các dòng kiểm thử vẫn được giữ nguyên.

## Thành viên 4 — Low Battery Detection & Testing

- [ ] Đọc Listing 1.1 và thống nhất quy tắc xử lý với Thành viên 3.
- [ ] Hoàn thiện `low_battery.py` để xác định phương tiện có quan sát hợp lệ với `battery_soc` dưới 15%.
- [ ] Kiểm thử cả Daily Count và Low Battery Detection. Kiểm tra ngày UTC, bản ghi không hợp lệ và các giá trị pin dưới, bằng và trên 15%. Dùng dữ liệu kiểm thử riêng nếu cần thêm trường hợp.
- [ ] Bàn giao mã nguồn, giải thích và minh chứng kiểm thử có kết quả kỳ vọng và kết quả thực tế.

**Nghiệm thu.** Phương tiện được phát hiện dựa trên quan sát hợp lệ dưới 15%. Quan sát đúng 15% không kích hoạt điều kiện. Kết quả kiểm thử của cả hai chức năng tái hiện được từ minh chứng.

Đặt nội dung thuyết minh và minh chứng tại [report/exercise_02/](../report/exercise_02/).
