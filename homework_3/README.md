
# Big Data — Homework 3

**Distributed Systems Foundations II**

`GROUP 1` · `LECTURE 04` · `ACADEMIC LAB`

---

## Overview

Homework 3 tập trung nghiên cứu các cơ chế xử lý dữ liệu trong hệ thống phân tán thông qua thực nghiệm trên Apache Spark và Apache Kafka.

| Exercise | Topic | Method | Lab |
|:---:|---|---|:---:|
| 01 | Partition Skew | Batch Processing | Lab 4 |
| 02 | Kafka Ordering | Distributed Messaging | Lab 2 |
| 03 | Watermarks | Stream Processing | Lab 5 |
| 04 | Fraud Detection | System Design | Optional |

Nhóm thống nhất hoàn thành đầy đủ bốn Exercise, bao gồm bài thiết kế tự chọn.

## Team & Responsibilities

| Thành viên | Phụ trách | Branch |
|---|---|---|
| Thành viên 1 | Partition Skew | `hw3/ex1-partition-skew` |
| Thành viên 2 | Kafka Ordering | `hw3/ex2-kafka-ordering` |
| Thành viên 3 | Watermarks | `hw3/ex3-watermarks` |
| Thành viên 4 | Fraud Detection | `hw3/ex4-fraud-design` |
| Hoàng Thị Ngọc Trâm | Project Management & Integration | Leader |

Mỗi thành viên chịu trách nhiệm triển khai, thực nghiệm và phân tích kết quả của bài tập được phân công. Leader phụ trách quản lý tiến độ, kiểm tra, tích hợp mã nguồn và tổng hợp báo cáo.

---

## Development Environment

| Technology | Configuration | Purpose |
|---|---|---|
| Python | 3.11 | Programming |
| Java | JDK 17 | Spark Runtime |
| Apache Spark | PySpark 3.5.x | Distributed Processing |
| Apache Kafka | Docker Compose, KRaft | Distributed Messaging |
| Matplotlib | Python Library | Data Visualization |
| Pytest | Python Library | Testing |
| Draw.io | Diagram Editor | System Design |
| GitHub | Git Repository | Version Control |

Môi trường phát triển được triển khai trên máy cá nhân. Kafka sử dụng Docker Compose để đơn giản hóa quá trình thiết lập và quản lý.

Các phiên bản thư viện cụ thể cần được thống nhất sau khi kiểm tra khả năng tương thích.

### Environment Check

```bash
python --version
java -version
git --version
```

Đối với Exercise 2:

```bash
docker --version
docker compose version
```

Khuyến khích sử dụng môi trường Python ảo riêng cho Homework 3.

---

## Project Structure

```text
homework_3/
│
├── exercise_1/          # Partition Skew
├── exercise_2/          # Kafka Ordering
├── exercise_3/          # Watermarks
├── exercise_4/          # Fraud Detection
│
├── report/              # Final Report
├── requirements.txt
├── HOMEWORK_GUIDE.md
├── AGENTS.md
└── README.md
```

Cấu trúc chung của các Exercise thực hành:

```text
exercise_n/
├── src/
├── data/
├── tests/
├── results/
│   ├── raw/
│   ├── processed/
│   └── figures/
└── README.md
```

| Directory | Description |
|---|---|
| `src/` | Mã nguồn chương trình |
| `data/` | Dataset được tạo trên máy cá nhân |
| `tests/` | Kiểm thử chương trình |
| `results/raw/` | Dữ liệu thực nghiệm gốc |
| `results/processed/` | Kết quả đã tổng hợp |
| `results/figures/` | Biểu đồ và ảnh minh chứng |

Exercise 2 sử dụng thêm `compose.yaml`, Exercise 3 có thư mục `checkpoints/` và Exercise 4 sử dụng `design/` cùng `diagrams/`.

---

## Getting Started

### Clone Repository

```bash
git clone https://github.com/Cham070306/Bigdata_Group1.git
cd Bigdata_Group1
git fetch origin
```

Nếu đã clone repository từ Homework trước, không cần clone lại.

### Checkout Assigned Branch

Ví dụ đối với Exercise 1:

```bash
git switch --track origin/hw3/ex1-partition-skew
```

Nếu nhánh đã tồn tại trên máy:

```bash
git switch hw3/ex1-partition-skew
```

Kiểm tra nhánh đang làm việc:

```bash
git branch --show-current
git status
```

### Git Workflow

```text
Assigned Branch
      │
      ▼
Development & Experiments
      │
      ▼
Commit & Push
      │
      ▼
Pull Request
      │
      ▼
Leader Review
      │
      ▼
Main
```

- Chỉ làm việc trên nhánh được phân công.
- Không push trực tiếp vào `main`.
- Không thay đổi Homework 1 và Homework 2.
- Không commit dataset lớn, file tạm hoặc môi trường ảo.
- Tạo Pull Request và thông báo Leader sau khi hoàn thành.

Ví dụ commit và push:

```bash
git status
git add homework_3/exercise_1/
git commit -m "feat(ex1): complete experiments"
git push origin hw3/ex1-partition-skew
```

---

# Exercise 01 — Partition Skew

`Apache Spark` · `Batch Processing` · `Performance Analysis`

## Objective

Khảo sát ảnh hưởng của Data Skew đến hiệu năng xử lý phân tán và đánh giá kỹ thuật Salting thông qua các phép toán GroupBy và Join.

## Dataset Configuration

Dataset chính thức gồm **10.000.000 bản ghi**, trong đó một HOT key chiếm 40% tổng số dữ liệu.

| Data Group | Records | Distribution |
|---|---:|---:|
| HOT Key | 4.000.000 | 40% |
| Regular Keys | 6.000.000 | 60% |
| **Total** | **10.000.000** | **100%** |

Cấu hình tham chiếu dựa trên ví dụ Lab 4 trong Lecture 04:

| Parameter | Configuration |
|---|---|
| Regular Keys | 10.000 |
| Shuffle Partitions | 200 |
| Random Seed | 42 |
| File Format | Parquet |

## Data Generation Modes

Dataset Generator cần hỗ trợ hai chế độ nhằm tối ưu quá trình phát triển chương trình.

| Configuration | Development | Benchmark |
|---|---:|---:|
| Total Records | 100.000 | 10.000.000 |
| HOT Records | 40.000 | 4.000.000 |
| Regular Records | 60.000 | 6.000.000 |
| HOT Key Ratio | 40% | 40% |
| Purpose | Development & Testing | Official Experiments |

**Development Mode:** Sử dụng dữ liệu nhỏ để phát triển, kiểm tra lỗi và kiểm thử tính chính xác.

**Benchmark Mode:** Sử dụng đầy đủ 10 triệu bản ghi để thu thập số liệu thực nghiệm chính thức.

Dataset phải được sinh bằng script sử dụng PySpark, lưu dưới định dạng Parquet và không được commit lên GitHub.

## Implementation Scope

- Tạo dataset và kiểm tra phân bố dữ liệu.
- Thực hiện GroupBy và Skewed Join.
- Áp dụng Salting.
- Thu thập số liệu trước và sau tối ưu.
- Đối chiếu tính chính xác của kết quả.

## Experiment Plan

| ID | Operation | Strategy | Repetitions |
|---|---|---|:---:|
| EXP01 | GroupBy | Baseline | 3 |
| EXP02 | GroupBy | Salting | 3 |
| EXP03 | Join | Baseline | 3 |
| EXP04 | Join | Salting | 3 |

**Total: 4 configurations · 12 benchmark runs**

Sử dụng cùng dataset, cấu hình Spark và môi trường thực nghiệm giữa Baseline và Salting.

## Evaluation Metrics

| Metric | Unit |
|---|---|
| Execution Time | Seconds |
| Median Task Duration | Milliseconds |
| Maximum Task Duration | Milliseconds |
| Shuffle Read | Bytes |
| Shuffle Write | Bytes |
| Output Record Count | Records |

## Visualization

| Figure | Content |
|---|---|
| Figure 01 | Execution Time Comparison |
| Figure 02 | Task Duration Distribution |

## Analysis

- Ảnh hưởng của Data Skew đến thời gian xử lý và Spark Task.
- Sự khác biệt giữa GroupBy và Join.
- Sự thay đổi của Execution Time và Shuffle sau khi áp dụng Salting.
- Tính tương đương của kết quả trước và sau tối ưu.

Kết luận phải dựa trên số liệu thực tế và không mặc định Salting luôn cải thiện hiệu năng.

---

# Exercise 02 — Kafka Ordering

`Apache Kafka` · `Consumer Groups` · `Message Ordering`

## Objective

Khảo sát ảnh hưởng của Partition Key và số lượng Consumer đến throughput, phân công Partition và thứ tự sự kiện trong Kafka.

## System Configuration

| Parameter | Configuration |
|---|---|
| Kafka Environment | Docker Compose |
| Topic Partitions | 6 |
| Vehicle IDs | 100 |
| Total Events | 100.000 – đề xuất |
| Random Seed | 42 |
| Consumer Group | Một group trong mỗi lượt chạy |
| Consumer Counts | 1, 2, 3, 6 |
| Partition Key | Vehicle ID / Random Key |

Dataset cần chứa thông tin định danh sự kiện, phương tiện, thứ tự sự kiện và thời điểm phát sinh để phục vụ thực nghiệm.

## Implementation Scope

- Khởi tạo môi trường Kafka.
- Tạo Topic và Dataset Generator.
- Xây dựng Producer và Consumer.
- Thực hiện các cấu hình Consumer Group.
- So sánh hai phương pháp lựa chọn Partition Key.
- Ghi nhận Partition Assignment và thứ tự sự kiện.

## Experiment Plan

| ID | Partition Key | Consumers | Repetitions |
|---|---|:---:|:---:|
| EXP01 | Vehicle ID | 1 | 3 |
| EXP02 | Vehicle ID | 2 | 3 |
| EXP03 | Vehicle ID | 3 | 3 |
| EXP04 | Vehicle ID | 6 | 3 |
| EXP05 | Random Key | 1 | 3 |
| EXP06 | Random Key | 2 | 3 |
| EXP07 | Random Key | 3 | 3 |
| EXP08 | Random Key | 6 | 3 |

**Total: 8 configurations · 24 experimental runs**

Cần kiểm soát Topic, Consumer Group, Offset và dữ liệu đầu vào giữa các lượt chạy.

## Evaluation Metrics

| Metric | Unit |
|---|---|
| Throughput | Messages/second |
| Partition Assignment | Partitions/consumer |
| Consumed Messages | Messages |
| Execution Time | Seconds |
| Missing Messages | Messages |
| Duplicate Messages | Messages |
| Observed Ordering Violations | Events |

## Visualization

| Figure | Content |
|---|---|
| Figure 01 | Throughput by Consumer Count |
| Figure 02 | Message Distribution across Consumers |

## Analysis

- Ảnh hưởng của số lượng Consumer đến Throughput.
- Cách các Partition được phân công giữa các Consumer.
- Sự khác biệt giữa Vehicle ID và Random Key.
- Khả năng duy trì thứ tự sự kiện và giới hạn của Kafka Ordering.

Cần phân biệt thứ tự trong Partition và thứ tự giữa nhiều Partition khi phân tích kết quả.

---

# Exercise 03 — Watermarks

`Structured Streaming` · `Event Time` · `Late Data`

## Objective

Khảo sát cách hệ thống Streaming xử lý sự kiện đến trễ và đánh giá ảnh hưởng của Watermark đối với độ trễ, State và độ đầy đủ dữ liệu.

## Dataset Configuration

| Event Group | Distribution | Events |
|---|---:|---:|
| On-time Events | 80% | 8.000 |
| Late up to 5 Minutes | 15% | 1.500 |
| Late 30 Minutes | 5% | 500 |
| **Total** | **100%** | **10.000** |

Quy mô 10.000 sự kiện là đề xuất của nhóm.

Dataset phải được tạo bằng script, mô phỏng đúng thứ tự đến của các sự kiện. Không cần chờ thời gian trễ thực tế 30 phút.

## Streaming Configuration

| Parameter | Configuration |
|---|---|
| Processing Engine | PySpark Structured Streaming |
| Event-time Window | 10 minutes |
| Watermarks | 2, 10, 60 minutes |
| Random Seed | 42 |
| Checkpoint | Riêng biệt cho từng lượt chạy |

## Implementation Scope

- Tạo dataset mô phỏng dữ liệu đến trễ.
- Kiểm tra phân bố các nhóm sự kiện.
- Xây dựng chương trình Streaming.
- Đếm sự kiện theo cửa sổ thời gian 10 phút.
- Thực nghiệm với ba cấu hình Watermark.
- Thu thập số liệu và đối chiếu với dữ liệu gốc.

## Experiment Plan

| ID | Window | Watermark | Repetitions |
|---|---|---|:---:|
| EXP01 | 10 min | 2 min | 3 |
| EXP02 | 10 min | 10 min | 3 |
| EXP03 | 10 min | 60 min | 3 |

**Total: 3 configurations · 9 experimental runs**

Các cấu hình phải sử dụng cùng nguồn dữ liệu và thứ tự đến. Cần bảo đảm Event Time tiến đủ để đánh giá các cửa sổ tương ứng.

## Evaluation Metrics

| Metric | Unit |
|---|---|
| Input Events | Events |
| Events Included in Results | Events |
| Dropped Late Events | Events |
| Output Delay | Time |
| State Size | Bytes |
| State Rows | Rows |
| Result Completeness | Percentage |

## Visualization

| Figure | Content |
|---|---|
| Figure 01 | Processed vs. Dropped Events |
| Figure 02 | Output Delay and State Size Comparison |

## Analysis

- Ảnh hưởng của Watermark đến số sự kiện được xử lý.
- Sự thay đổi của độ trễ xuất kết quả.
- Sự thay đổi của State.
- Sự đánh đổi giữa độ đầy đủ dữ liệu và độ trễ hệ thống.

Không giả định trước số sự kiện bị loại bỏ. Cần phân biệt thời gian mô phỏng và thời gian thực thi thực tế.

---

# Exercise 04 — Fraud Detection System Design

`System Architecture` · `High Throughput` · `Fault Tolerance`

## Objective

Thiết kế hệ thống phát hiện gian lận thanh toán với hai yêu cầu nghiệp vụ:

| System Requirement | Target |
|---|---:|
| Transaction Throughput | 200.000 transactions/s |
| Fraud Alert Latency | Below 2 seconds |

## Design Scope

| Component | Design Requirement |
|---|---|
| Partition Key | Lựa chọn khóa phân vùng phù hợp |
| Partitions | Ước tính số lượng Partition |
| Replication Factor | Xác định yêu cầu chịu lỗi |
| ACKs | Phân tích độ bền dữ liệu và độ trễ |
| Consumer Groups | Xác định chức năng và khả năng xử lý song song |
| Checkpoint | Đề xuất cơ chế khôi phục |
| Late Data Policy | Xử lý sự kiện đến trễ |
| Duplicate Data Policy | Xử lý sự kiện trùng lặp |

Mỗi quyết định thiết kế cần có giả định, lý do lựa chọn, phân tích sự đánh đổi và giới hạn.

## System Diagrams

| Diagram | Format | Description |
|---|---|---|
| System Architecture Diagram | Draw.io / SVG | Kiến trúc tổng thể |
| Sequence Diagram | Draw.io / SVG | Luồng giao dịch đến khi phát cảnh báo |

## Analysis

- Khả năng đáp ứng Throughput mục tiêu.
- Khả năng đáp ứng giới hạn Alert Latency.
- Khả năng chịu lỗi và phục hồi hệ thống.
- Chính sách xử lý dữ liệu đến trễ và trùng lặp.
- Những giả định và giới hạn của thiết kế.

Exercise 4 chỉ yêu cầu thiết kế và phân tích kiến trúc. Không bắt buộc xây dựng hoặc thực nghiệm hệ thống với lưu lượng thực tế 200.000 giao dịch mỗi giây.

---

## Experimental Summary

| Exercise | Configurations | Runs | Charts | Diagrams |
|---|:---:|:---:|:---:|:---:|
| Partition Skew | 4 | 12 | 2 | — |
| Kafka Ordering | 8 | 24 | 2 | — |
| Watermarks | 3 | 9 | 2 | — |
| Fraud Detection | — | — | — | 2 |
| **Total** | **15** | **45** | **6** | **2** |

## Experimental Standards

Nhằm bảo đảm tính minh bạch và khả năng tái lập kết quả:

- Cố định Random Seed.
- Sử dụng cùng dataset giữa các cấu hình cần so sánh.
- Ghi nhận đầy đủ cấu hình phần cứng và phần mềm.
- Thực hiện ba lần chạy cho mỗi cấu hình chính thức.
- Lưu số liệu của từng lượt chạy.
- Tổng hợp Median, Min và Max khi phù hợp.
- Ghi nhận cả những lượt chạy thất bại.
- Không tạo hoặc điều chỉnh số liệu để phù hợp với kết quả kỳ vọng.

Các thông số như Development Mode, Random Seed, quy mô dataset Exercise 2 và 3, số lần lặp, số lượng biểu đồ và sơ đồ là quy chuẩn bổ sung của nhóm.

## Results & Documentation

| Deliverable | Ex01 | Ex02 | Ex03 | Ex04 |
|---|:---:|:---:|:---:|:---:|
| Source Code | ✓ | ✓ | ✓ | — |
| Dataset Generator | ✓ | ✓ | ✓ | — |
| Experimental Results | ✓ | ✓ | ✓ | — |
| Screenshots / Logs | ✓ | ✓ | ✓ | — |
| Visualization | ✓ | ✓ | ✓ | — |
| Testing | ✓ | ✓ | ✓ | — |
| System Diagrams | — | — | — | ✓ |
| Analysis | ✓ | ✓ | ✓ | ✓ |
| README | ✓ | ✓ | ✓ | ✓ |

Toàn bộ số liệu, biểu đồ, logs và hình ảnh minh chứng phải được tạo từ quá trình thực nghiệm thực tế.

---

## Academic Integrity

Nhóm áp dụng nguyên tắc **Anti AI Slop** trong toàn bộ quá trình thực hiện Homework 3.

AI chỉ được sử dụng để:

- Giải thích kiến thức.
- Hỗ trợ lập kế hoạch.
- Hướng dẫn tìm hiểu lỗi.
- Review và góp ý mã nguồn.
- Hỗ trợ hiểu phương pháp kiểm thử.

Không sử dụng AI để tạo sẵn lời giải, làm hoàn chỉnh bài tập, viết mã nguồn nghiệp vụ thay thành viên hoặc tạo kết quả thực nghiệm giả.

Mỗi thành viên phải chịu trách nhiệm và có khả năng giải thích toàn bộ nội dung do mình thực hiện.

---

## Submission

Sản phẩm cuối cùng là **Lab Report — PDF**, bao gồm số liệu thực nghiệm, hình ảnh minh chứng và phân tích từng Exercise.

| Grading Criteria | Weight |
|---|---:|
| Measurements | 40% |
| Analysis | 40% |
| Clarity | 20% |

**Deadline:** Before Lecture 05.

**Reference:** Lecture 04 — Distributed Systems Foundations II, Homework (Page 35).

---

*Big Data and Its Applications · Group 1*
