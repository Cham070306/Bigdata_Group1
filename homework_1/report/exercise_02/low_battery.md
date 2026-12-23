# EX2 — Low Battery Detection & Testing

## Yêu cầu

Tìm các `vehicle_id` có ít nhất một quan sát hợp lệ với `battery_soc < 15`.
Quan sát đúng 15% không được chọn. Dữ liệu được hiểu theo UTC.

## Phương pháp

`exercise_02/low_battery.py` đọc Parquet tại `exercise_02/data/telemetry/`
qua `telemetry_base.load_telemetry`, dùng chung `valid_telemetry` với Daily
Count để áp dụng quy tắc của Listing 1.1 (`vehicle_id` không null, tốc độ
0–250, pin 0–100), lọc pin dưới 15%, lấy mã xe duy nhất rồi hiển thị.
CSV gốc được giữ nguyên, gồm cả các dòng sai để kiểm thử bước validation.

## Kết quả và kiểm thử

Chạy `python -m unittest exercise_02.test_low_battery -v` từ thư mục gốc
với PySpark 4.0.1, Python 3.12 và JDK 17. Để chuẩn bị Parquet cho lần chạy
đầu cuối, dùng `python exercise_02/prepare_data.py`.

| Trường hợp | Kỳ vọng | Thực tế |
| --- | --- | --- |
| CSV mẫu 6 dòng, gồm tốc độ -10 và pin 110 | 4 dòng hợp lệ; xe pin thấp là V2 | Đạt |
| Base Summary trên CSV mẫu (tốc độ trung bình, tốc độ tối đa, pin thấp nhất, `event_count`) | V1: (40, 50, 60, 2); V2: (30, 40, 10, 2) | Đạt |
| Pin 14.9, 15.0 và 15.1 | Chỉ chọn xe có 14.9 | Đạt |
| Hai quan sát pin thấp của cùng xe | Mã xe xuất hiện một lần | Đạt |
| Tốc độ âm, pin âm, mã xe null | Không chọn các bản ghi sai | Đạt |
| Daily Count trên CSV mẫu | 08/09/2026 UTC: 4 bản ghi hợp lệ | Đạt |
| Daily Count qua mốc nửa đêm UTC | 08/09: 1; 09/09: 1; bỏ dòng tốc độ sai và dòng không có thời gian | Đạt |

Ba kiểm thử tự động đã chạy thành công trên Windows sau khi tích hợp code
Daily Count của thành viên 3. Daily Count bỏ quan sát không có `event_time`
vì không thể gán ngày, còn ba điều kiện validation gốc vẫn dùng chung.

Lệnh chạy trực tiếp `python exercise_02/low_battery.py` trên máy Windows hiện
chưa hoàn tất: Spark/Hadoop không ghi hoặc đọc được Parquet cục bộ vì thiếu
thành phần native Windows (`winutils.exe` / `NativeIO$Windows.access0`).
Đây là giới hạn môi trường kiểm thử, không phải kết quả kiểm thử đạt.

## Kết luận và tài liệu

Hàm xử lý trả về V2 trên dữ liệu mẫu và xử lý đúng ngưỡng pin 15%.
Cần chạy lại chương trình đầu cuối với Parquet sau khi môi trường Hadoop
trên Windows được cấu hình, hoặc trên môi trường khác có hỗ trợ đầy đủ.

- `BigData_Lecture01.pdf`, Listing 1.1 và yêu cầu EX2 (slide 41–47, 52–53).
- `exercise_02/README.md` và `HOMEWORK_GUIDE.md` của nhóm.
- Apache Hadoop, [WindowsProblems](https://cwiki.apache.org/confluence/spaces/HADOOP2/pages/120730292/WindowsProblems).
