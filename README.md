# Big Data Homework — Group 1

Bài tập nhóm gồm ba Exercise trong slide 53 của `BigData_Lecture01.pdf`. Dùng bản bài giảng được cung cấp trong môn học để đối chiếu đề bài và Listing 1.1.

| Exercise | Mục tiêu |
| --- | --- |
| [Exercise 1](exercise_01/README.md) | Đánh giá workload của dữ liệu NYC Yellow Taxi và xác định khi nào cần xử lý phân tán. |
| [Exercise 2](exercise_02/README.md) | Tái hiện Listing 1.1 bằng PySpark, bổ sung Daily Count và Low Battery Detection. |
| [Exercise 3](exercise_03/README.md) | Đề xuất kiến trúc Big Data cho IoT theo yêu cầu về throughput, độ trễ và lưu trữ. |

## Phân công và branch

| Thành viên | Vai trò | Nhiệm vụ | Branch |
| --- | --- | --- | --- |
| Thành viên 1 | Leader & QA | Quản lý, phân công, review, kiểm thử và tổng hợp báo cáo | `main` |
| Thành viên 2 | Exercise 1 | Workload Assessment | `exercise-01` |
| Thành viên 3 | Exercise 2 | Data Preparation & Daily Count | `exercise-02-daily-count` |
| Thành viên 4 | Exercise 2 | Low Battery Detection & Testing | `exercise-02-low-battery` |
| Thành viên 5 | Exercise 3 | Big Data Architecture | `exercise-03` |

## Cấu trúc repository

```text
Bigdata_Group1/
├── exercise_01/
│   ├── data/yellow_tripdata_2025-01.parquet  # Tải về máy
│   ├── explore_data.py
│   └── README.md
├── exercise_02/
│   ├── data/
│   │   ├── telemetry.csv
│   │   └── telemetry/                      # Parquet tạo trên máy
│   ├── telemetry_base.py
│   ├── daily_count.py
│   ├── low_battery.py
│   └── README.md
├── exercise_03/
│   ├── diagrams/
│   └── README.md
├── report/
│   ├── README.md
│   ├── exercise_01/
│   ├── exercise_02/
│   └── exercise_03/
├── .gitignore
├── requirements.txt
└── README.md
```

Các thư mục chờ nội dung dùng `.gitkeep` khi cần. Git lưu CSV mẫu và bỏ qua Parquet được tải hoặc tạo trên máy.

## Thiết lập môi trường

Sau khi cài Python 3.12 và JDK 17 cho macOS ARM64, chạy:

```bash
git clone https://github.com/Cham070306/Bigdata_Group1.git
cd Bigdata_Group1
export JAVA_HOME="$(/usr/libexec/java_home -v 17)"
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python --version
"$JAVA_HOME/bin/java" -version
python -c "import pyspark; print(pyspark.__version__)"
```

Chạy các lệnh trong README của từng Exercise từ thư mục gốc và kích hoạt lại `.venv` khi mở terminal mới. [Tài liệu PySpark 4.0.1](https://spark.apache.org/docs/4.0.1/api/python/getting_started/install.html)

## Quy trình GitHub

1. Clone repository và chạy `git fetch origin` khi Leader thông báo tài liệu bàn giao đã lên `main`.
2. Chạy `git switch <branch>` để chuyển sang branch được phân công, rồi chạy `git merge origin/main` để lấy tài liệu và dữ liệu mới nhất trước khi bắt đầu.
3. Xem `git status` và `git diff`, commit các file liên quan rồi chạy `git push -u origin <branch>`.
4. Mở Pull Request từ branch công việc vào `main`. Nêu nội dung, lệnh chạy và kết quả kiểm tra.
5. Leader review và kiểm thử. Thành viên cập nhật Pull Request theo phản hồi. Leader merge khi đạt tiêu chí nghiệm thu.

Tránh force push, reset lịch sử Git hoặc ghi đè công việc của người khác. Thành viên 3 và 4 thống nhất quy tắc xử lý telemetry và trao đổi trước khi sửa phần dùng chung.

## Timeline dự kiến

| Ngày | Công việc |
| --- | --- |
| 1 | Phân công và chuẩn bị tài nguyên |
| 2 | Kiểm tra tiến độ |
| 3 | Bàn giao bản đầu tiên |
| 4 | Review, kiểm thử và chỉnh sửa |
| 5 | Tổng hợp báo cáo |

Timeline có thể điều chỉnh theo hạn nộp thực tế.

## Bàn giao và tiến độ

Nộp mã nguồn hoặc sơ đồ vào thư mục Exercise tương ứng. Đặt nội dung và minh chứng trong thư mục của Exercise dưới `report/` theo [khung báo cáo](report/README.md). Trong Pull Request, ghi rõ phần đã làm, cách tái hiện kết quả và phần còn vướng. Chỉ đưa CSV mẫu vào Git khi chia sẻ dữ liệu bài tập. Giữ các file Parquet trên máy và kiểm tra thông tin nhạy cảm trước khi commit.

- [ ] Leader duyệt tài liệu, phân công và chuẩn bị branch.
- [ ] Thành viên 2 bàn giao Workload Assessment.
- [ ] Thành viên 3 bàn giao chương trình gốc và Daily Count.
- [ ] Thành viên 4 bàn giao Low Battery Detection và kết quả kiểm thử hai chức năng.
- [ ] Thành viên 5 bàn giao sơ đồ Draw.io và thuyết minh.
- [ ] Leader review, kiểm thử và tổng hợp báo cáo.
