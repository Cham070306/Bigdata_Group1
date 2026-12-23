# EXERCISE 2 – QUALITY ASSURANCE REPORT

## 1. Executive Summary

**Ngày kiểm tra** 18/12/2026, Asia/Ho_Chi_Minh. QA đối chiếu repo, đề bài, dữ liệu, logic PySpark, CLI, test của thành viên và tài liệu bàn giao trên macOS ARM64. Căn cứ gồm slide 41–46, 52–53 của `BigData_Lecture01.pdf`, `HOMEWORK_GUIDE.md`, README tổng và README Exercise 2. Slide 42–43 quy định đọc Parquet, đúng ba điều kiện validation và bốn chỉ số theo xe. Slide 53 yêu cầu phần đếm theo ngày và tìm xe có pin dưới 15%.

| Cấu hình | Revision đã kiểm tra | Kết luận |
|---|---|---|
| Main đối chiếu | `6ce8da4fb0ff3dbd9a26945dd3c76b45a7eacc2a` | Baseline từ GitHub |
| `exercise-02-daily-count` | `3bedb266df26cde6dd7af62a632a3ad2fb3e51d5` | **CHANGES REQUIRED** |
| `exercise-02-low-battery` | `c4b1fdd795f2614cdb693e54475b16412b7f103e` | **APPROVED** |
| Cây tích hợp | `2310edbc02351dde2375ef4e53ec9d8e52643161` | **APPROVED** |

Low Battery đã chứa commit Daily Count và các cập nhật dùng chung. Cây tích hợp qua được ba CLI, ba test thành viên và toàn bộ kiểm thử độc lập thuộc yêu cầu cốt lõi. Hai điểm còn lại trên cây tích hợp là alias cột đếm Base Summary và xử lý timestamp hỏng ngoài mẫu chuẩn.

### Dashboard

| Hạng mục | Daily Count Branch | Low Battery Branch | Integration |
|---|---|---|---|
| Environment | PASS | PASS | PASS |
| Dataset | FAIL ở đường dẫn mặc định, fixture chuẩn đọc được | PASS, Parquet tái tạo từ CSV | PASS, Parquet tái tạo từ CSV |
| Validation | Mẫu PASS, lọc dư timestamp null | PASS | PASS |
| Base Summary | Bốn số đo PASS, entry point thiếu | Bốn số đo và CLI PASS, alias khác slide | Bốn số đo và CLI PASS, alias khác slide |
| Daily Count | PASS khi truyền CSV | PASS sau khi chuẩn bị Parquet | PASS sau khi chuẩn bị Parquet |
| Low Battery | N/A | PASS | PASS |
| Functional Testing | FAIL ở luồng chạy mặc định và loader Parquet | PASS yêu cầu chính | PASS yêu cầu chính |
| Edge Case Testing | FAIL ở validation timestamp null, parser có giới hạn | PASS các biên bắt buộc, parser có giới hạn | PASS các biên bắt buộc, parser có giới hạn |
| Code Quality | Cần sửa hợp đồng dữ liệu, validation và CLI | Đạt phạm vi bài tập | Đạt phạm vi bài tập |
| Documentation | Thiếu hướng dẫn và báo cáo trên branch | Có báo cáo Low Battery, README cần cập nhật | Thiếu phần báo cáo riêng Base Summary và Daily Count |
| Final Status | **CHANGES REQUIRED** | **APPROVED** | **APPROVED** |

## 2. Repository Review

- Working tree ban đầu sạch trên `exercise-02-low-battery`. Local `main` ở `2739baf` chậm một commit so với `origin/main`. Fetch GitHub thành công vào bản Git bare trong `/tmp`, xác nhận hash cả ba branch. `origin/main` mới hơn vì commit `6ce8da4` thêm sơ đồ Exercise 3. Local tracking refs và các branch đang làm việc giữ nguyên.
- Daily Count tách tại `cce01fd` và chỉ có commit `3bedb26` thêm `exercise_02/daily_count.py` và `exercise_02/telemetry_base.py` theo diff ba chấm. Diff hai đầu với main có 14 đường dẫn hiện là D do snapshot thiếu tài liệu, CSV và các phần scaffold được thêm trên main sau khi tách. Lịch sử riêng của Daily Count chỉ ghi nhận hai file thêm. Cây thử hợp nhất main + Daily Count giữ lại CSV và tài liệu.
- Low Battery có commit triển khai `b984858`, merge main `c6f25b8`, merge Daily Count `f28b1f2`, rồi `c4b1fdd` đồng bộ loader Parquet, validation, CLI và test. Diff với main sửa `exercise_02/{telemetry_base,daily_count,low_battery}.py`, thêm `exercise_02/test_low_battery.py` và `report/exercise_02/low_battery.md`. Phần chỉnh Base Summary và Daily Count vượt phân công riêng của thành viên 4 và đã được QA lại trên cây chung.
- Không thấy file `.venv`, cache, `.DS_Store`, Parquet sinh tự động hoặc đường dẫn dữ liệu cố định theo máy trong cây Git của ba revision. `.DS_Store` và Parquet hiện có trên máy là file cục bộ. Không thấy thay đổi Exercise 2 từ hai branch này trên main hoặc commit ngoài Exercise 2 trong diff công việc. QA không xác minh lịch sử PR hoặc quyền branch protection trên GitHub.

## 3. Environment Verification

| Hạng mục | Quan sát |
|---|---|
| OS và kiến trúc | macOS 26.5.1, arm64 |
| Python | 3.12.16 từ `.venv` |
| Java | Temurin OpenJDK 17.0.21.1, ARM64 |
| Spark và Py4J | PySpark 4.0.1 và Py4J 0.10.9.9, đúng `requirements.txt`. `pip check` báo không có dependency hỏng. |
| SparkSession | Khởi tạo local Spark thành công và `spark.range(3).count()` trả 3. CLI và test thực thi qua JVM cục bộ. |

Sandbox mặc định chặn bind loopback và DNS. Fetch trong bản sao tạm và các tiến trình Spark được chạy với quyền cần thiết. Lần QA đầu báo `PYTHON_VERSION_MISMATCH` vì Python worker lấy 3.9 từ PATH. Chạy lại với `PYSPARK_PYTHON` trỏ tới `.venv/bin/python` cho cả hai tiến trình. Ma trận sử dụng lần chạy đã khắc phục môi trường. Kiểm tra Windows nằm ngoài môi trường hiện có.

## 4. Dataset Verification

Schema đọc sau chuẩn hoá là `vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE`. TC30 khớp đủ tên, kiểu và giá trị của sáu dòng theo schema kỳ vọng. TC34 đọc Parquet đã có trong workspace và khớp đủ sáu dòng với CSV mẫu. Quy trình README tái tạo Parquet trong Low Battery và Integration với schema tường minh, múi giờ UTC và `errorifexists`. TC24 kiểm tra UTC ở cả trước và sau nửa đêm. Lịch sử CSV chỉ có commit thêm dữ liệu `95efc49`. CSV của Low Battery và main giống nhau. Snapshot Daily Count chưa chứa CSV, nên QA dùng bản CSV chính thức từ main làm fixture cho nhánh này.

| Chỉ số | Kỳ vọng | Quan sát |
|---|---:|---:|
| Raw | 6 | 6 |
| Valid | 4 | 4 |
| Invalid | 2 | 2 |
| Valid rate | 66,67% | 66,67% |
| Invalid rate | 33,33% | 33,33% |

Hai dòng ngoài miền là V1 có speed -10 và V2 có pin 110, cùng lúc 12:00:20 UTC. Các biên tốc độ 0 và 250, biên pin 0 và 100 đều đạt. ID null, tốc độ null và pin null đều bị loại. Daily Count độc lập lọc thêm timestamp null ở validation dùng chung. Low Battery và cây tích hợp giữ dòng đó trong validation Listing 1.1 và loại tại bước Daily Count vì thiếu ngày. Với timestamp chuỗi hỏng, cả hai cách nạp đều phát sinh `CAST_INVALID_INPUT` khi Spark đánh giá biểu thức.

## 5. Functional Review

### 5.1. Base Summary

| Xe | Kỳ vọng theo slide 46 (avg, max, min battery, count) | Kết quả thực nghiệm |
|---|---|---|
| V1 | (40.0, 50.0, 60.0, 2) | (40.0, 50.0, 60.0, 2) ở cả ba cấu hình |
| V2 | (30.0, 40.0, 10.0, 2) | (30.0, 40.0, 10.0, 2) ở cả ba cấu hình |

TC12 kiểm bằng bản ghi Spark có cấu trúc. Daily Count độc lập chỉ in Base Summary từ CLI Daily Count. Chạy trực tiếp `telemetry_base.py` trên nhánh đó thoát mã 0 và không có output. CLI Base Summary ở hai cấu hình còn lại đọc Parquet, in đủ bốn chỉ số rồi đóng Spark trong `finally`. Alias thực tế là `record_count`, slide 43 là `event_count`.

### 5.2. Daily Count

Theo quy ước nhóm, cả ba cấu hình gọi validation trước khi `to_date` và gom nhóm. Kết quả mẫu là **2026-09-08 → 4**, fixture nhiều ngày là **2026-09-08 → 2** và **2026-09-09 → 3**, fixture qua nửa đêm là **1 + 1**. Dataset rỗng trả kết quả rỗng. Các giá trị khớp khi so sánh theo ngày. Cột thực tế `event_date` và `count` biểu diễn ngày và số bản ghi như yêu cầu. Nhánh Daily Count cần truyền CSV bên ngoài để chạy độc lập.

### 5.3. Low Battery

Kết quả mẫu trên Low Battery và Integration là **V2**, đúng kỳ vọng. Hàm gọi validation dùng chung trước khi lọc nghiêm ngặt `battery_soc < 15`, chiếu ID và loại trùng. Đã kiểm thử pin 0, 14, 15, 16, nhiều dòng cùng xe, tốc độ âm, tập rỗng và trường hợp xe từng xuống dưới ngưỡng rồi phục hồi. Xe vẫn được phát hiện theo quan sát hợp lệ trong lịch sử. CLI đọc Parquet mặc định và đóng Spark đúng luồng.

## 6. Test Case Results

| Cấu hình | Lượt test | PASS | FAIL | BLOCKED | NOT RUN | Pass Rate |
|---|---:|---:|---:|---:|---:|---:|
| Daily Count | 35 | 22 | 5 | 0 | 8 | 81,48% |
| Low Battery | 35 | 32 | 2 | 0 | 1 | 94,12% |
| Integration | 35 | 32 | 2 | 0 | 1 | 94,12% |
| **Tổng** | **105** | **86** | **9** | **0** | **10** | **90,53%** |

Có 35 test ID. Pass Rate = PASS / (PASS + FAIL) × 100. Bảng tính theo lượt chạy và gồm cả tiêu chí QA bổ sung. Tám lượt NOT RUN thuộc Low Battery trên cấu hình Daily Count. Hai lượt còn lại dành cho tình huống thiếu CSV trên snapshot độc lập. Các lượt CLI và unittest thành viên được ghi riêng. [Bảng đầy đủ và trích xuất CLI](TEST_RESULTS.md)

## 7. Code Quality Review

| Tiêu chí | Đánh giá |
|---|---|
| Correctness | Aggregation, ngưỡng pin và kết quả mẫu đều tính từ dữ liệu. Điểm lệch chính của Daily Count là nguồn vào và điều kiện timestamp ở validation chung. |
| Readability | Tên hàm mô tả đúng nhiệm vụ, docstring ngắn, tách loader, validation và aggregation. Daily Count đời đầu có một dòng import dài. Phiên tích hợp trình bày các import gọn hơn. |
| Maintainability | Shared module cho ba chương trình, có `--input` ở Daily Count để thử dataset khác. Các hàm xử lý nhận DataFrame. Low Battery CLI dùng đường dẫn mặc định, có thể thử dữ liệu khác qua hàm. |
| Portability | Dùng `Path(__file__)` giải đường dẫn theo repo. README ở bản tích hợp hướng dẫn dependency và dựng Parquet. Nhánh Daily Count độc lập thiếu README và dữ liệu mặc định. Thành viên 4 nêu giới hạn Parquet trên Windows, còn QA xác nhận chạy trên macOS. |
| Performance | Job dùng Spark DataFrame, `filter`, `groupBy`, `agg` và `distinct`. `collect()` nằm trong test dữ liệu nhỏ. Mỗi CLI có một SparkSession. Daily Count gọi `count()` lặp trên dữ liệu thô và phần cache, có thể giữ mỗi số đếm một lần. |

### Execution Plan và Partitioning

Không thấy đường ghi `partitionBy` theo ngày hoặc minh chứng execution plan trước và sau partitioning ở hai branch. Slide 52 mục 4 là Practical Activity và `HOMEWORK_GUIDE.md` xếp vào phần bổ sung. Slide 53 yêu cầu Daily Count và Low Battery. So sánh `explain("formatted")` và kiểm chứng partition pruning được ghi **N/A** cho phần triển khai này. Không có kết luận hiệu năng từ sáu bản ghi.

## 8. Integration Testing

`git merge-tree --write-tree` được chạy trong kho Git bare tạm. Main + Daily Count cho cây `991311d89b7b5ed00de1c6ebd13a27148547819a` và main + Low Battery cho cây `2310edbc02351dde2375ef4e53ec9d8e52643161`. Daily Count + Low Battery cho cùng cây `2310edbc…`. Tất cả lệnh merge-tree trả 0 và không có conflict về tên file hoặc nội dung. Cả main và commit Daily Count đã là tổ tiên của Low Battery, nên tích hợp đủ hai phần qua revision Low Battery là đường đơn giản.

Merge thử riêng Daily Count vào main cung cấp CSV nhưng vẫn dùng loader CSV trái với README Parquet, Base Summary riêng vẫn thiếu entry point và Low Battery còn là placeholder rỗng trên main. Cây tích hợp đủ hai phần đã thống nhất loader Parquet, validation, múi giờ UTC và cách import. Test thành viên qua đường package import và ba CLI qua đường import từ script đều thành công. Suite độc lập trên cây tích hợp có 32 PASS, 2 FAIL ngoài tiêu chí chức năng chính, 1 NOT RUN do phạm vi.

## 9. Report Review

| Nội dung | Đạt | Cần bổ sung hoặc cập nhật |
|---|---|---|
| Problem Statement, Low Battery, Conclusion | `report/exercise_02/low_battery.md` nêu đúng mục tiêu, pin dưới 15 và kết quả V2 | Cập nhật lần chạy đầu cuối trên macOS, giữ mô tả về phạm vi phép thử Windows của thành viên |
| Dataset Description, Data Schema, Data Validation | README có quy trình, schema và ba quy tắc. Báo cáo Low Battery có phương pháp và giữ nguyên CSV. | Đưa schema và số raw/valid/invalid vào báo cáo nộp. Chú thích timestamp null được xử lý ở Daily Count. |
| Base Summary và Daily Count | Bảng test Low Battery ghi kỳ vọng khớp lần chạy QA | Thiếu phần thuyết minh riêng của thành viên Daily Count, kết quả đầu cuối và minh chứng mẫu nhiều ngày |
| Testing Results và Discussion | Ba unittest của thành viên tái hiện được trên macOS. Bảng đối chiếu có thử biên 15% và qua nửa đêm. | Thêm output thực tế và môi trường. Sửa dòng 25 cho rõ có hai quan sát dưới ngưỡng của xe BELOW, 14,9 và 10. Không thấy ảnh minh chứng Exercise 2 trong các revision đã đọc. |
| README Exercise 2 | Lệnh chuẩn bị Parquet đã chạy thành công | Dòng 40 còn ghi mã nguồn đang chờ triển khai. Trên Daily Count độc lập các README và báo cáo chưa có trong snapshot. |

## 10. Bug Report

**0 Critical · 3 Major · 2 Minor · 2 Suggestions.** Mỗi mục là một vấn đề gốc, có thể xuất hiện ở nhiều lượt kiểm thử.

| Bug ID | Branch, vị trí, phụ trách | Severity | Tái hiện và bằng chứng | Kỳ vọng / Thực tế | Đề xuất |
|---|---|---|---|---|---|
| EX2-01 | Daily Count · `exercise_02/telemetry_base.py:22–28,61–62` · Thành viên 3 | Major | Chạy CLI Daily Count trên snapshot và chạy TC32, TC35. CLI trả 1, `PATH_NOT_FOUND`. Loader nhận Parquet báo thiếu cột. | Đường dẫn có dữ liệu sau bước chuẩn bị và loader đọc Parquet theo Listing 1.1 / Loader mặc định là CSV và branch thiếu file. | Đồng bộ baseline từ main và dùng loader, schema, đường dẫn Parquet đã có ở bản tích hợp. |
| EX2-02 | Daily Count · `exercise_02/telemetry_base.py:51–62`, `daily_count.py:30–33` · Thành viên 3 | Major | Chạy `python exercise_02/telemetry_base.py`. Exit 0, stdout rỗng. | Entry point in bốn thống kê / Chỉ định nghĩa hàm, Base Summary được gọi từ daily CLI. | Dùng entry point của bản tích hợp có vòng đời Spark hoàn chỉnh. |
| EX2-03 | Daily Count · `exercise_02/telemetry_base.py:41–48` · Thành viên 3 | Major | TC28 truyền một dòng hợp lệ về ID, tốc độ và pin, timestamp null. Số sau validation là 0. | Listing 1.1 giữ 1 dòng / Lọc timestamp null thay đổi tập quan sát dùng được cho Base Summary. | Đưa điều kiện loại thiếu ngày vào riêng bước Daily Count như trên cây tích hợp. |
| EX2-04 | Cả hai branch và integration · `exercise_02/telemetry_base.py:57` (Daily) và `:52` (Low) · Thành viên 3 và 4 | Minor | TC31 kiểm tra schema output. | `event_count` theo slide 43 / Alias `record_count`, số đếm vẫn đúng. | Đổi alias đồng bộ với unittest và báo cáo nếu nhóm giữ schema theo slide. |
| EX2-05 | Daily Count và Low Battery · `report/exercise_02/`, `exercise_02/README.md:40` (Low) · Thành viên 3 và 4 | Minor | Đọc cây branch và report. Chỉ thấy báo cáo Low Battery trên cây tích hợp. | Có thuyết minh và minh chứng Base Summary, Daily Count, Low Battery / Thiếu phần riêng của thành viên 3 và README còn mô tả trạng thái cũ. | Bổ sung nội dung mục 9 và cập nhật lệnh, trạng thái, bằng chứng. |
| EX2-06 | Cả hai branch và integration · `exercise_02/telemetry_base.py:35` (Daily) và `:31` (Low) · Thành viên 3 và 4 | Suggestion | TC33 dùng `event_time=not-a-date`. Spark phát sinh `CAST_INVALID_INPUT`. | Theo đề xuất QA, bỏ dòng đó khỏi Daily Count / Job lỗi khi đánh giá timestamp. | Nếu nhóm cần dữ liệu ngoài mẫu, dùng parse chịu lỗi như `try_to_timestamp` và báo số timestamp không parse được. |
| EX2-07 | Cả hai branch và integration · `exercise_02/daily_count.py:27–29` (Daily) và `:35–37` (Low) · Thành viên 3 | Suggestion | Đọc CLI và quan sát raw/valid được dùng lại trong ba dòng in. | Có thể lấy mỗi count một lần / Thực hiện lặp các Spark action. | Giữ `input_count`, `valid_count` và tính hiệu để in. |

## 11. Feedback for Members

### Thành viên phụ trách Daily Count

Bốn số đo Base Summary, đếm mẫu, nhiều ngày, UTC và dữ liệu rỗng đều đúng khi truyền CSV. Xử lý EX2-01 đến EX2-03 bằng các thay đổi tương ứng đã xuất hiện trên cây tích hợp. Bổ sung giải thích và bằng chứng chạy Base Summary và Daily Count. **CHANGES REQUIRED** cho snapshot Daily Count độc lập.

### Thành viên phụ trách Low Battery

Đạt ngưỡng nghiêm ngặt, tập ID duy nhất, lọc bản ghi sai và phát hiện quan sát thấp trong lịch sử. CLI Parquet và ba unittest chạy qua trên macOS. Bổ sung trích output thật vào báo cáo, làm rõ fixture có pin 14,9 và 10, cập nhật README và phối hợp thống nhất alias Base Summary. **APPROVED** cho snapshot Low Battery đã review.

## 12. Final Acceptance

| Revision | Trạng thái | Quyết định merge |
|---|---|---|
| Daily Count `3bedb26` | **CHANGES REQUIRED** | Chưa duyệt snapshot này làm bản tích hợp riêng. Commit đã có trong Low Battery. |
| Low Battery `c4b1fdd` | **APPROVED** | Đủ điều kiện QA để Leader merge vào main đã kiểm tra. |
| Cây tích hợp `2310edbc` | **APPROVED** | Tích hợp thành công trên macOS. |

Phạm vi thực nghiệm gồm macOS ARM64, dữ liệu mẫu và fixture nhỏ. Không có phép đo partition pruning hoặc hiệu năng quy mô lớn. Không kiểm thử lại Windows. Các file QA nằm trong `qa/exercise_02/`. Source và dataset của thành viên được giữ nguyên trong workspace.
