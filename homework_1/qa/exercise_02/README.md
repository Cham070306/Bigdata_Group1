# Chạy lại QA Exercise 2

Yêu cầu Git có `git merge-tree --write-tree`, Python trong `.venv`, JDK 17 và các phiên bản trong `requirements.txt`. Dùng terminal có quyền mở socket loopback cho Spark. Chạy từ thư mục gốc của repo.

```bash
export JAVA_HOME="$(/usr/libexec/java_home -v 17)"
bash qa/exercise_02/run_qa.sh
```

Để lưu bảng Markdown, dùng `bash qa/exercise_02/run_qa.sh > /tmp/exercise02-results.md 2> /tmp/exercise02-spark.log`. Runner trả mã 1 khi có FAIL hoặc BLOCKED. Các dòng của bộ test đều được in trước khi runner kết thúc. Hash mặc định trùng phiên QA. Có thể dùng `QA_MAIN_REF`, `QA_DAILY_REF` và `QA_LOW_REF` để chọn commit đã có trong kho Git tạm. Với bộ hash khác, runner cần commit Low Battery đã chứa commit Daily Count để cây tích hợp đại diện đủ hai phần công việc.

Runner tạo bản Git bare và giải nén các cây vào thư mục tạm. Cả ba suite dùng CSV chuẩn từ `main` làm fixture. Snapshot Daily Count thiếu CSV mặc định được phát hiện riêng bằng TC32 và lần chạy CLI. Snapshot Low Battery và cây tích hợp dùng Parquet sinh từ fixture với schema tường minh. TC34 đọc Parquet có sẵn trong workspace nếu thư mục tồn tại. `test_data/multi_day.csv` là fixture nhiều ngày. Các fixture biên còn lại nằm trong `test_telemetry.py`, được đưa vào DataFrame có schema cố định. Test gọi trực tiếp loader, validation và phép tổng hợp của thành viên. So sánh kết quả có cấu trúc theo giá trị, bỏ qua thứ tự dòng.

Để kiểm tra entry point trên snapshot đã giải nén, chạy từ thư mục gốc của snapshot với Python trong `.venv`. Trên Low Battery và cây tích hợp, tạo Parquet bằng khối lệnh có sẵn trong `exercise_02/README.md` trước.

```bash
python exercise_02/telemetry_base.py
python exercise_02/daily_count.py
python exercise_02/low_battery.py
python -m unittest exercise_02.test_low_battery -v
```

Riêng snapshot Daily Count có thể chạy `python exercise_02/daily_count.py --input /duong/dan/telemetry.csv`. Dùng path đến bản sao CSV chuẩn ở `main`. Đối với timestamp sai định dạng, TC33 kiểm tra theo chính sách QA đề xuất là giữ job chạy và loại dòng khỏi Daily Count. Đây là tiêu chí bổ sung.
