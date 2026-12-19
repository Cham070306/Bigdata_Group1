# EXERCISE 2 – TEST RESULTS

35 test ID, 105 lượt kiểm tra trên 3 cấu hình. Tổng **86 PASS · 9 FAIL · 0 BLOCKED · 10 NOT RUN**. Trong 10 lượt NOT RUN, 8 là kiểm thử Low Battery ngoài phạm vi Daily Count độc lập, 2 là kiểm tra đường dẫn của snapshot Daily Count vốn không áp dụng trên hai cấu hình Parquet. CLI cho hai cấu hình Parquet được kiểm tra riêng bên dưới. Pass Rate = PASS / (PASS + FAIL) × 100 = **90,53%**.

Trong các bảng, “daily” là snapshot Daily Count, “low” là snapshot Low Battery, “integrated” là cây hợp nhất với main. Cột Evidence ghi chuỗi gọi hàm được chạy. Các fixture biên dùng xe TEST, thời gian 2026-09-08 12:00:00 UTC, speed 30 và pin 50 nếu không ghi khác. TC09 chỉ kiểm validation trên Daily Count. TC33 dùng kết quả kỳ vọng theo chính sách QA bổ sung.

### daily

| ID | Test | Input | Expected | Actual | Status | Error | Evidence | Severity |
|---|---|---|---|---|---|---|---|---|
| TC01 | Đọc mẫu | CSV mẫu hoặc Parquet tạo từ CSV | 6 | 6 | PASS | — | load_telemetry → count | — |
| TC02 | Validation mẫu | 6 dòng mẫu | 4 | 4 | PASS | — | valid_telemetry → count | — |
| TC03 | ID null | (None, '2026-09-08 12:00:00', 30.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC04 | Tốc độ âm | ('TEST', '2026-09-08 12:00:00', -1.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC05 | Tốc độ biên dưới | ('TEST', '2026-09-08 12:00:00', 0.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC06 | Tốc độ biên trên | ('TEST', '2026-09-08 12:00:00', 250.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC07 | Tốc độ vượt biên | ('TEST', '2026-09-08 12:00:00', 251.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC08 | Pin âm | ('TEST', '2026-09-08 12:00:00', 30.0, -1.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC09 | Pin 0 | ('TEST', '2026-09-08 12:00:00', 30.0, 0.0) | 1 | 1 | PASS | — | validation và Low Battery nếu áp dụng | — |
| TC10 | Pin 100 | ('TEST', '2026-09-08 12:00:00', 30.0, 100.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC11 | Pin vượt biên | ('TEST', '2026-09-08 12:00:00', 30.0, 101.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC12 | Bốn chỉ số Base Summary | Mẫu sau validation | [('V1', 40.0, 50.0, 60.0, 2), ('V2', 30.0, 40.0, 10.0, 2)] | [('V1', 40.0, 50.0, 60.0, 2), ('V2', 30.0, 40.0, 10.0, 2)] | PASS | — | base_summary → collect | — |
| TC13 | Daily Count mẫu | Mẫu sau validation | [('2026-09-08', 4)] | [('2026-09-08', 4)] | PASS | — | daily_count → collect | — |
| TC14 | Daily Count nhiều ngày | test_data/multi_day.csv | [('2026-09-08', 2), ('2026-09-09', 3)] | [('2026-09-08', 2), ('2026-09-09', 3)] | PASS | — | load_telemetry → daily_count | — |
| TC15 | Pin dưới 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 14.0)] | [('TEST',)] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC16 | Pin bằng 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 15.0)] | [] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC17 | Pin trên 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 16.0)] | [] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC18 | Loại ID trùng | [('TEST', '2026-09-08 12:00:00', 30.0, 14.0), ('TEST', '2026-09-08 12:00:00', 30.0, 10.0)] | [('TEST',)] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC19 | Không có pin thấp | [('TEST', '2026-09-08 12:00:00', 30.0, 50.0), ('OTHER', '2026-09-08 12:00:00', 30.0, 100.0)] | [] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC20 | Pin thấp nhưng speed sai | [('TEST', '2026-09-08 12:00:00', -1.0, 10.0)] | [] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC21 | Dataset rỗng có schema | vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE | [[], []] | [[], []] | PASS | — | collect trên các hàm thành viên | — |
| TC22 | Speed null | ('TEST', '2026-09-08 12:00:00', None, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC23 | Battery null | ('TEST', '2026-09-08 12:00:00', 30.0, None) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC24 | Biên ngày UTC | [('TEST', '2026-09-08 23:59:59', 30.0, 50.0), ('TEST', '2026-09-09 00:00:00', 30.0, 50.0)] | ('UTC', [('2026-09-08', 1), ('2026-09-09', 1)]) | ('UTC', [('2026-09-08', 1), ('2026-09-09', 1)]) | PASS | — | create_spark + daily_count | — |
| TC25 | Kết quả đổi theo đầu vào | [('NEW', '2026-09-08 12:00:00', 77.0, 5.0)] | ([('NEW', 77.0, 77.0, 5.0, 1)], [('2026-09-08', 1)], None) | ([('NEW', 77.0, 77.0, 5.0, 1)], [('2026-09-08', 1)], None) | PASS | — | Ba phép tổng hợp trên fixture mới | — |
| TC26 | Mẫu Low Battery | 6 dòng mẫu | [('V2',)] | — | NOT RUN | N/A về chức năng | load_telemetry → low_battery_vehicles | — |
| TC27 | Pin thấp trong lịch sử, sau đó phục hồi | [('TEST', '2026-09-08 12:00:00', 30.0, 10.0), ('TEST', '2026-09-08 13:00:00', 30.0, 70.0)] | [('TEST',)] | — | NOT RUN | N/A về chức năng | low_battery_vehicles → collect | — |
| TC28 | Validation Listing 1.1 khi timestamp null | ('TEST', None, 30.0, 50.0) | 1 | 0 | FAIL | Kết quả khác kỳ vọng | valid_telemetry → count | Major |
| TC29 | Daily Count bỏ ngày null | ('TEST', None, 30.0, 50.0) | [] | [] | PASS | — | daily_count → collect | — |
| TC30 | Schema và đủ giá trị mẫu | sample.csv | ('struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>', [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)]) | ('struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>', [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)]) | PASS | — | load_telemetry → schema + collect | — |
| TC31 | Tên cột theo Listing 1.1 | Base Summary | event_count | record_count | FAIL | Kết quả khác kỳ vọng | base_summary → columns | Minor |
| TC32 | Đường dẫn dữ liệu mặc định tồn tại | Snapshot nguyên branch hoặc đã chuẩn bị theo README | True | False | FAIL | Kết quả khác kỳ vọng | default_input_path → exists | Major |
| TC33 | Timestamp sai định dạng | event_time=not-a-date | [] | DateTimeException [CAST_INVALID_INPUT] | FAIL | Kết quả khác kỳ vọng | load_telemetry → valid_telemetry → daily_count | Suggestion |
| TC34 | Parquet sẵn trên máy tương đương CSV | Parquet workspace, chỉ đọc | [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)] | [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)] | PASS | — | spark.read.parquet → collect | — |
| TC35 | Loader đọc Parquet như Listing 1.1 | Parquet tạo từ CSV mẫu | 6 | — | FAIL | ValueError: Missing required columns: ['battery_soc', 'event_time', 'speed_kmh', 'vehicle_id'] | load_telemetry → count | Major |

PASS 22 · FAIL 5 · BLOCKED 0 · NOT RUN 8

### low

| ID | Test | Input | Expected | Actual | Status | Error | Evidence | Severity |
|---|---|---|---|---|---|---|---|---|
| TC01 | Đọc mẫu | CSV mẫu hoặc Parquet tạo từ CSV | 6 | 6 | PASS | — | load_telemetry → count | — |
| TC02 | Validation mẫu | 6 dòng mẫu | 4 | 4 | PASS | — | valid_telemetry → count | — |
| TC03 | ID null | (None, '2026-09-08 12:00:00', 30.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC04 | Tốc độ âm | ('TEST', '2026-09-08 12:00:00', -1.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC05 | Tốc độ biên dưới | ('TEST', '2026-09-08 12:00:00', 0.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC06 | Tốc độ biên trên | ('TEST', '2026-09-08 12:00:00', 250.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC07 | Tốc độ vượt biên | ('TEST', '2026-09-08 12:00:00', 251.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC08 | Pin âm | ('TEST', '2026-09-08 12:00:00', 30.0, -1.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC09 | Pin 0 | ('TEST', '2026-09-08 12:00:00', 30.0, 0.0) | (1, [('TEST',)]) | (1, [('TEST',)]) | PASS | — | validation và Low Battery nếu áp dụng | — |
| TC10 | Pin 100 | ('TEST', '2026-09-08 12:00:00', 30.0, 100.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC11 | Pin vượt biên | ('TEST', '2026-09-08 12:00:00', 30.0, 101.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC12 | Bốn chỉ số Base Summary | Mẫu sau validation | [('V1', 40.0, 50.0, 60.0, 2), ('V2', 30.0, 40.0, 10.0, 2)] | [('V1', 40.0, 50.0, 60.0, 2), ('V2', 30.0, 40.0, 10.0, 2)] | PASS | — | base_summary → collect | — |
| TC13 | Daily Count mẫu | Mẫu sau validation | [('2026-09-08', 4)] | [('2026-09-08', 4)] | PASS | — | daily_count → collect | — |
| TC14 | Daily Count nhiều ngày | test_data/multi_day.csv | [('2026-09-08', 2), ('2026-09-09', 3)] | [('2026-09-08', 2), ('2026-09-09', 3)] | PASS | — | load_telemetry → daily_count | — |
| TC15 | Pin dưới 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 14.0)] | [('TEST',)] | [('TEST',)] | PASS | — | low_battery_vehicles → collect | — |
| TC16 | Pin bằng 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 15.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC17 | Pin trên 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 16.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC18 | Loại ID trùng | [('TEST', '2026-09-08 12:00:00', 30.0, 14.0), ('TEST', '2026-09-08 12:00:00', 30.0, 10.0)] | [('TEST',)] | [('TEST',)] | PASS | — | low_battery_vehicles → collect | — |
| TC19 | Không có pin thấp | [('TEST', '2026-09-08 12:00:00', 30.0, 50.0), ('OTHER', '2026-09-08 12:00:00', 30.0, 100.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC20 | Pin thấp nhưng speed sai | [('TEST', '2026-09-08 12:00:00', -1.0, 10.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC21 | Dataset rỗng có schema | vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE | [[], [], []] | [[], [], []] | PASS | — | collect trên các hàm thành viên | — |
| TC22 | Speed null | ('TEST', '2026-09-08 12:00:00', None, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC23 | Battery null | ('TEST', '2026-09-08 12:00:00', 30.0, None) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC24 | Biên ngày UTC | [('TEST', '2026-09-08 23:59:59', 30.0, 50.0), ('TEST', '2026-09-09 00:00:00', 30.0, 50.0)] | ('UTC', [('2026-09-08', 1), ('2026-09-09', 1)]) | ('UTC', [('2026-09-08', 1), ('2026-09-09', 1)]) | PASS | — | create_spark + daily_count | — |
| TC25 | Kết quả đổi theo đầu vào | [('NEW', '2026-09-08 12:00:00', 77.0, 5.0)] | ([('NEW', 77.0, 77.0, 5.0, 1)], [('2026-09-08', 1)], [('NEW',)]) | ([('NEW', 77.0, 77.0, 5.0, 1)], [('2026-09-08', 1)], [('NEW',)]) | PASS | — | Ba phép tổng hợp trên fixture mới | — |
| TC26 | Mẫu Low Battery | 6 dòng mẫu | [('V2',)] | [('V2',)] | PASS | — | load_telemetry → low_battery_vehicles | — |
| TC27 | Pin thấp trong lịch sử, sau đó phục hồi | [('TEST', '2026-09-08 12:00:00', 30.0, 10.0), ('TEST', '2026-09-08 13:00:00', 30.0, 70.0)] | [('TEST',)] | [('TEST',)] | PASS | — | low_battery_vehicles → collect | — |
| TC28 | Validation Listing 1.1 khi timestamp null | ('TEST', None, 30.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC29 | Daily Count bỏ ngày null | ('TEST', None, 30.0, 50.0) | [] | [] | PASS | — | daily_count → collect | — |
| TC30 | Schema và đủ giá trị mẫu | sample.csv | ('struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>', [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)]) | ('struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>', [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)]) | PASS | — | load_telemetry → schema + collect | — |
| TC31 | Tên cột theo Listing 1.1 | Base Summary | event_count | record_count | FAIL | Kết quả khác kỳ vọng | base_summary → columns | Minor |
| TC32 | Đường dẫn dữ liệu mặc định tồn tại | Snapshot nguyên branch hoặc đã chuẩn bị theo README | True | — | NOT RUN | Parquet được sinh theo README và kiểm tra CLI riêng | default_input_path → exists | — |
| TC33 | Timestamp sai định dạng | event_time=not-a-date | [] | DateTimeException [CAST_INVALID_INPUT] | FAIL | Kết quả khác kỳ vọng | load_telemetry → valid_telemetry → daily_count | Suggestion |
| TC34 | Parquet sẵn trên máy tương đương CSV | Parquet workspace, chỉ đọc | [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)] | [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)] | PASS | — | spark.read.parquet → collect | — |
| TC35 | Loader đọc Parquet như Listing 1.1 | Parquet tạo từ CSV mẫu | 6 | 6 | PASS | — | load_telemetry → count | — |

PASS 32 · FAIL 2 · BLOCKED 0 · NOT RUN 1

### integrated

| ID | Test | Input | Expected | Actual | Status | Error | Evidence | Severity |
|---|---|---|---|---|---|---|---|---|
| TC01 | Đọc mẫu | CSV mẫu hoặc Parquet tạo từ CSV | 6 | 6 | PASS | — | load_telemetry → count | — |
| TC02 | Validation mẫu | 6 dòng mẫu | 4 | 4 | PASS | — | valid_telemetry → count | — |
| TC03 | ID null | (None, '2026-09-08 12:00:00', 30.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC04 | Tốc độ âm | ('TEST', '2026-09-08 12:00:00', -1.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC05 | Tốc độ biên dưới | ('TEST', '2026-09-08 12:00:00', 0.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC06 | Tốc độ biên trên | ('TEST', '2026-09-08 12:00:00', 250.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC07 | Tốc độ vượt biên | ('TEST', '2026-09-08 12:00:00', 251.0, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC08 | Pin âm | ('TEST', '2026-09-08 12:00:00', 30.0, -1.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC09 | Pin 0 | ('TEST', '2026-09-08 12:00:00', 30.0, 0.0) | (1, [('TEST',)]) | (1, [('TEST',)]) | PASS | — | validation và Low Battery nếu áp dụng | — |
| TC10 | Pin 100 | ('TEST', '2026-09-08 12:00:00', 30.0, 100.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC11 | Pin vượt biên | ('TEST', '2026-09-08 12:00:00', 30.0, 101.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC12 | Bốn chỉ số Base Summary | Mẫu sau validation | [('V1', 40.0, 50.0, 60.0, 2), ('V2', 30.0, 40.0, 10.0, 2)] | [('V1', 40.0, 50.0, 60.0, 2), ('V2', 30.0, 40.0, 10.0, 2)] | PASS | — | base_summary → collect | — |
| TC13 | Daily Count mẫu | Mẫu sau validation | [('2026-09-08', 4)] | [('2026-09-08', 4)] | PASS | — | daily_count → collect | — |
| TC14 | Daily Count nhiều ngày | test_data/multi_day.csv | [('2026-09-08', 2), ('2026-09-09', 3)] | [('2026-09-08', 2), ('2026-09-09', 3)] | PASS | — | load_telemetry → daily_count | — |
| TC15 | Pin dưới 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 14.0)] | [('TEST',)] | [('TEST',)] | PASS | — | low_battery_vehicles → collect | — |
| TC16 | Pin bằng 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 15.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC17 | Pin trên 15 | [('TEST', '2026-09-08 12:00:00', 30.0, 16.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC18 | Loại ID trùng | [('TEST', '2026-09-08 12:00:00', 30.0, 14.0), ('TEST', '2026-09-08 12:00:00', 30.0, 10.0)] | [('TEST',)] | [('TEST',)] | PASS | — | low_battery_vehicles → collect | — |
| TC19 | Không có pin thấp | [('TEST', '2026-09-08 12:00:00', 30.0, 50.0), ('OTHER', '2026-09-08 12:00:00', 30.0, 100.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC20 | Pin thấp nhưng speed sai | [('TEST', '2026-09-08 12:00:00', -1.0, 10.0)] | [] | [] | PASS | — | low_battery_vehicles → collect | — |
| TC21 | Dataset rỗng có schema | vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE | [[], [], []] | [[], [], []] | PASS | — | collect trên các hàm thành viên | — |
| TC22 | Speed null | ('TEST', '2026-09-08 12:00:00', None, 50.0) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC23 | Battery null | ('TEST', '2026-09-08 12:00:00', 30.0, None) | 0 | 0 | PASS | — | valid_telemetry → count | — |
| TC24 | Biên ngày UTC | [('TEST', '2026-09-08 23:59:59', 30.0, 50.0), ('TEST', '2026-09-09 00:00:00', 30.0, 50.0)] | ('UTC', [('2026-09-08', 1), ('2026-09-09', 1)]) | ('UTC', [('2026-09-08', 1), ('2026-09-09', 1)]) | PASS | — | create_spark + daily_count | — |
| TC25 | Kết quả đổi theo đầu vào | [('NEW', '2026-09-08 12:00:00', 77.0, 5.0)] | ([('NEW', 77.0, 77.0, 5.0, 1)], [('2026-09-08', 1)], [('NEW',)]) | ([('NEW', 77.0, 77.0, 5.0, 1)], [('2026-09-08', 1)], [('NEW',)]) | PASS | — | Ba phép tổng hợp trên fixture mới | — |
| TC26 | Mẫu Low Battery | 6 dòng mẫu | [('V2',)] | [('V2',)] | PASS | — | load_telemetry → low_battery_vehicles | — |
| TC27 | Pin thấp trong lịch sử, sau đó phục hồi | [('TEST', '2026-09-08 12:00:00', 30.0, 10.0), ('TEST', '2026-09-08 13:00:00', 30.0, 70.0)] | [('TEST',)] | [('TEST',)] | PASS | — | low_battery_vehicles → collect | — |
| TC28 | Validation Listing 1.1 khi timestamp null | ('TEST', None, 30.0, 50.0) | 1 | 1 | PASS | — | valid_telemetry → count | — |
| TC29 | Daily Count bỏ ngày null | ('TEST', None, 30.0, 50.0) | [] | [] | PASS | — | daily_count → collect | — |
| TC30 | Schema và đủ giá trị mẫu | sample.csv | ('struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>', [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)]) | ('struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>', [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)]) | PASS | — | load_telemetry → schema + collect | — |
| TC31 | Tên cột theo Listing 1.1 | Base Summary | event_count | record_count | FAIL | Kết quả khác kỳ vọng | base_summary → columns | Minor |
| TC32 | Đường dẫn dữ liệu mặc định tồn tại | Snapshot nguyên branch hoặc đã chuẩn bị theo README | True | — | NOT RUN | Parquet được sinh theo README và kiểm tra CLI riêng | default_input_path → exists | — |
| TC33 | Timestamp sai định dạng | event_time=not-a-date | [] | DateTimeException [CAST_INVALID_INPUT] | FAIL | Kết quả khác kỳ vọng | load_telemetry → valid_telemetry → daily_count | Suggestion |
| TC34 | Parquet sẵn trên máy tương đương CSV | Parquet workspace, chỉ đọc | [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)] | [('V1', '2026-09-08 12:00:00', 30.0, 70.0), ('V1', '2026-09-08 12:00:10', 50.0, 60.0), ('V1', '2026-09-08 12:00:20', -10.0, 65.0), ('V2', '2026-09-08 12:00:00', 20.0, 20.0), ('V2', '2026-09-08 12:00:10', 40.0, 10.0), ('V2', '2026-09-08 12:00:20', 30.0, 110.0)] | PASS | — | spark.read.parquet → collect | — |
| TC35 | Loader đọc Parquet như Listing 1.1 | Parquet tạo từ CSV mẫu | 6 | 6 | PASS | — | load_telemetry → count | — |

PASS 32 · FAIL 2 · BLOCKED 0 · NOT RUN 1

## Kiểm thử CLI và unittest thành viên

Các lượt CLI và unittest sau nằm ngoài 105 lượt của ma trận. Chạy trên các cây Git được giải nén vào thư mục tạm. Hai cấu hình Low Battery và Integration tự tạo Parquet theo README trước khi chạy CLI.

| Cây | Lệnh hoặc tác vụ | Exit | Kết quả quan sát |
|---|---|---:|---|
| Daily Count | `python exercise_02/daily_count.py` | 1 | `[PATH_NOT_FOUND]` đối với `exercise_02/data/telemetry.csv` |
| Daily Count | `python exercise_02/telemetry_base.py` | 0 | stdout và stderr đều rỗng |
| Daily Count | `python exercise_02/daily_count.py --input <CSV chuẩn>` | 0 | Raw 6, invalid 2, valid 4, Base Summary khớp bốn số đo, ngày 2026-09-08 có 4 |
| main + Daily Count | `python exercise_02/daily_count.py` | 0 | CSV do main cung cấp. Cùng kết quả với lệnh truyền CSV của Daily Count. |
| main + Daily Count | `python exercise_02/low_battery.py` | 0 | File placeholder từ main, stdout và stderr rỗng |
| Low Battery và Integration, mỗi cây | Khối tạo Parquet trong README | 0 | Tạo thư mục Parquet từ 6 dòng |
| Low Battery và Integration, mỗi cây | `python exercise_02/telemetry_base.py` | 0 | Raw 6, invalid 2, valid 4, V1 (40, 50, 60, 2), V2 (30, 40, 10, 2) |
| Low Battery và Integration, mỗi cây | `python exercise_02/daily_count.py` | 0 | Ngày 2026-09-08 có 4 bản ghi |
| Low Battery và Integration, mỗi cây | `python exercise_02/low_battery.py` | 0 | Một dòng, V2 |
| Low Battery và Integration, mỗi cây | `python -m unittest exercise_02.test_low_battery -v` | 0 | `Ran 3 tests`, `OK` |

Trích kết quả CLI của cây tích hợp.

```text

telemetry_base.py
Input records: 6
Invalid records: 2
Valid records: 4
+----------+-------------+-------------+---------------+------------+
|vehicle_id|avg_speed_kmh|max_speed_kmh|min_battery_soc|record_count|
+----------+-------------+-------------+---------------+------------+
|V1        |40.0         |50.0         |60.0           |2           |
|V2        |30.0         |40.0         |10.0           |2           |
+----------+-------------+-------------+---------------+------------+

daily_count.py
Input records: 6
Invalid records: 2
Valid records: 4
+----------+-------------+-------------+---------------+------------+
|vehicle_id|avg_speed_kmh|max_speed_kmh|min_battery_soc|record_count|
+----------+-------------+-------------+---------------+------------+
|V1        |40.0         |50.0         |60.0           |2           |
|V2        |30.0         |40.0         |10.0           |2           |
+----------+-------------+-------------+---------------+------------+
+----------+-----+
|event_date|count|
+----------+-----+
|2026-09-08|4    |
+----------+-----+

low_battery.py
+----------+
|vehicle_id|
+----------+
|V2        |
+----------+

```
