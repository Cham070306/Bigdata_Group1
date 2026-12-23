# Hướng dẫn thực hiện 3 Exercise – Big Data Homework

**Group 1 · Leader & QA**

| Bài tập | Kiến thức trọng tâm | Hình thức |
|---|---|---|
| EX1 | Workload Assessment | Khảo sát và phân tích |
| EX2 | PySpark Vehicle Telemetry | Lập trình và kiểm thử |
| EX3 | Big Data Architecture | Thiết kế và giải thích |

## I. Exercise 1 – Workload Assessment

**Phụ trách:** Thành viên 2 · **Tham khảo:** Slide 4–13, 30–32, 63.

### Bước 1. Xác định bài toán

Khảo sát NYC Yellow Taxi tháng 01/2025 nhằm thống kê chuyến đi, nhu cầu theo thời gian và khu vực, doanh thu, dữ liệu bất thường và truy vấn lịch sử. Mục tiêu là đánh giá nhu cầu xử lý phân tán.

### Bước 2. Khảo sát dữ liệu

Nguồn: [NYC TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page). [Tải Parquet](https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet).

```bash
python exercise_01/explore_data.py
```

| Thông tin | Cách xác định |
|---|---|
| Số bản ghi | `df.count()` |
| Số cột | `len(df.columns)` |
| Kiểu dữ liệu | `df.printSchema()` |
| Dữ liệu mẫu | `df.show()` |
| Dung lượng | `ls -lh` |
| Khoảng thời gian | Min/max timestamp |
| Dữ liệu thiếu | Kiểm tra null |

### Bước 3. Phân tích 5V

| 5V | Nội dung cần thực hiện |
|---|---|
| 💾 Volume | Số bản ghi, dung lượng tháng, tăng trưởng, lưu trữ dài hạn |
| ⚡ Velocity | Tốc độ phát sinh trung bình, cao điểm, nhu cầu xử lý nhanh |
| 🧩 Variety | Định dạng, schema, kiểu dữ liệu, thay đổi schema |
| 🛡️ Veracity | Null, trùng lặp, thời gian, quãng đường và chi phí bất thường |
| 📈 Value | Quyết định phân bổ taxi, nhu cầu, tối ưu vận tải |

- Dung lượng năm ≈ dung lượng tháng × 12.
- Tốc độ trung bình = số sự kiện / số giây khảo sát.

Phân biệt tốc độ phát sinh chuyến đi với tốc độ ingestion. Ước tính lưu trữ cần xét bản sao, metadata và dữ liệu đã xử lý.

### Bước 4. Đặc điểm workload bổ sung

| Đặc điểm | Câu hỏi |
|---|---|
| Access Patterns | Truy vấn theo ngày, khu vực hay toàn bộ lịch sử? |
| Mutability | Append-only hay thường xuyên cập nhật? |
| SLA | Truy vấn và báo cáo cần phản hồi trong bao lâu? |

SLA là giả định của hệ thống, không phải số liệu có sẵn trong dataset.

### Bước 5. Đánh giá nhu cầu phân tán

```mermaid
flowchart TD
 A[Đánh giá workload] --> B{Một máy đáp ứng SLA, dung lượng, chi phí và độ sẵn sàng?}
 B -->|Có| C[Single-node]
 B -->|Không| D[Cân nhắc Distributed System]
 style C fill:#d1fae5,color:#065f46
 style D fill:#dbeafe,color:#1e40af
```

Không kết luận rằng hàng triệu bản ghi bắt buộc phải xử lý phân tán. PySpark local không phải triển khai cluster.

### Sản phẩm bàn giao

- [ ] Code khảo sát và minh chứng số liệu thực tế.
- [ ] Phân tích đủ 5V, Access Patterns, Mutability, SLA.
- [ ] Kết luận Distribution có cơ sở.

---

## II. Exercise 2 – PySpark Vehicle Telemetry

**Phụ trách:** Thành viên 3 và 4 · **Tham khảo:** Slide 41–47, 52–53.

### Bước 1. Dữ liệu đầu vào

File `exercise_02/data/telemetry.csv`. Tất cả bản ghi thuộc ngày 08/09/2026, UTC.

| Vehicle ID | Event time | Speed (km/h) | Battery (%) |
|---|---|---:|---:|
| V1 | 12:00:00 | 30 | 70 |
| V1 | 12:00:10 | 50 | 60 |
| V2 | 12:00:00 | 20 | 20 |
| V2 | 12:00:10 | 40 | 10 |
| V1 | 12:00:20 | **-10** | 65 |
| V2 | 12:00:20 | 30 | **110** |

### Bước 2. Listing 1.1

```mermaid
flowchart TD
 A[Parquet Dataset] --> B[Data Validation] --> C[Clean Data]
 C --> D[Base Summary]
 C --> E[Daily Count]
 C --> F[Low Battery]
 style C fill:#d1fae5,color:#065f46
```

Validation: vehicle_id không null; speed_kmh từ 0–250; battery_soc từ 0–100. Base Summary thống kê tốc độ trung bình, tối đa, pin thấp nhất và số bản ghi theo phương tiện.

### Bước 3. Thành viên 3 – Daily Count

File: `telemetry_base.py`, `daily_count.py`.

| Thứ tự | Công việc | Hàm PySpark |
|---|---|---|
| 1 | Khởi tạo Spark | SparkSession |
| 2 | Đọc Parquet | read.parquet() |
| 3 | Kiểm tra dữ liệu | filter() |
| 4 | Thống kê gốc | groupBy(), agg() |
| 5 | Trích xuất ngày | to_date() |
| 6 | Nhóm theo ngày | groupBy() |
| 7 | Đếm bản ghi | count() |
| 8 | Hiển thị | show() |

Thống nhất đếm dữ liệu hợp lệ sau validation, sử dụng UTC.

### Bước 4. Thành viên 4 – Low Battery Detection

File: `low_battery.py`.

| Thứ tự | Công việc | Hàm PySpark |
|---|---|---|
| 1 | Dùng dữ liệu hợp lệ | filter() |
| 2 | Lọc pin dưới 15% | col() |
| 3 | Lấy mã phương tiện | select() |
| 4 | Loại mã trùng | distinct() |
| 5 | Hiển thị | show() |
| 6 | Kiểm thử | Đối chiếu đầu vào |

Pin bằng 15% không được chọn.

### Bước 5. QA Checklist

- [ ] Dữ liệu đầu vào: 6 bản ghi.
- [ ] Dữ liệu không hợp lệ: 2 bản ghi.
- [ ] Dữ liệu hợp lệ: 4 bản ghi.
- [ ] Base Summary khớp kết quả slide 46.
- [ ] Daily Count đếm đúng theo ngày.
- [ ] Low Battery xác định đúng phương tiện.
- [ ] Kiểm thử biên pin bằng 15%.
- [ ] Chạy lại được sau khi clone repository.

Bổ sung dữ liệu kiểm thử nhiều ngày riêng biệt, không thay đổi CSV gốc. Bàn giao ba file Python, kết quả chạy, giải thích code và kiểm thử. Execution Plan ở slide 52 là hoạt động bổ sung, chưa cần thực hiện nếu giảng viên không yêu cầu.

---

## III. Exercise 3 – Big Data Architecture

**Phụ trách:** Thành viên 5 · **Tham khảo:** Slide 16–29, 48–51.

### Bước 1. Yêu cầu hệ thống

| Throughput | Alert Latency | Retention |
|---|---|---|
| **50.000 events/s** | **Dưới 5 giây** | **2 năm** |

### Bước 2. Ước tính workload

Giả định tốc độ duy trì liên tục: 50.000 × 86.400 = 4,32 tỷ events/ngày. Hai năm ≈ 730 ngày. Dung lượng = số sự kiện × kích thước event.

| Event | MB/s | GB/ngày | PB/2 năm |
|---:|---:|---:|---:|
| 100 B | 5 | 432 | 0,315 |
| 200 B | 10 | 864 | 0,631 |
| 500 B | 25 | 2.160 | 1,577 |
| 1.000 B | 50 | 4.320 | 3,154 |

Dung lượng thô theo đơn vị thập phân, chưa tính nén, bản sao và metadata.

### Bước 3. Sáu tầng kiến trúc

```mermaid
flowchart TD
 A[01. Sources] --> B[02. Ingestion] --> C[03. Storage] --> D[04. Processing] --> E[05. Serving] --> F[06. Consumption]
 G[Governance and Security] -.-> A & B & C & D & E & F
 style G fill:#dbeafe,color:#1e40af
```

Đây là khung nghiên cứu, không bắt buộc luồng thực tế tuần tự.

| Tầng | Vai trò | Công nghệ tham khảo |
|---|---|---|
| Sources | Phát sinh sự kiện | IoT Sensors, MQTT |
| Ingestion | Tiếp nhận | Kafka |
| Storage | Lưu trữ | Object Storage, HDFS, Parquet |
| Processing | Xử lý | Spark Structured Streaming, Flink |
| Serving | Cung cấp dữ liệu | Database, Data Warehouse |
| Consumption | Sử dụng dữ liệu | Dashboard, Alert Service |

Governance & Security xuyên suốt: bảo mật, chất lượng, lineage, monitoring.

### Bước 4. Batch và Streaming

```mermaid
flowchart LR
 A[IoT Events] --> B[Stream Processing] --> C[Alert Service]
 D[Historical Data] --> E[Batch Processing] --> F[Reports]
 style B fill:#dbeafe,color:#1e40af
 style E fill:#ede9fe,color:#5b21b6
```

Streaming phục vụ cảnh báo nhanh; batch phục vụ báo cáo lịch sử. Giải thích cách kết nối hai nhánh.

### Bước 5. Xử lý sự cố

| Sự cố | Giải pháp nghiên cứu |
|---|---|
| Thiết bị mất kết nối | Buffer, retry |
| Ingestion quá tải | Partitioning, buffering |
| Máy chủ lỗi | Replication, failover |
| Dữ liệu trùng | Deduplication |
| Processing gián đoạn | Checkpoint, replay |
| Cảnh báo chậm | Monitoring, scaling |
| Mất dữ liệu lưu trữ | Backup, replication |

Giải thích tác động và khả năng phục hồi, không chỉ liệt kê công nghệ.

### Bước 6. Vẽ sơ đồ

Dùng [Draw.io](https://app.diagrams.net/), lưu `exercise_03/diagrams/architecture.drawio`. Thể hiện nguồn, các tầng, luồng dữ liệu, nhánh cảnh báo, lưu trữ lịch sử và độ tin cậy.

- [ ] Sơ đồ kiến trúc.
- [ ] Workload estimation và giả định.
- [ ] Giải thích từng tầng và lựa chọn công nghệ.
- [ ] Failure handling và khả năng đáp ứng SLA.

Không cần dataset hoặc triển khai Kafka, Hadoop, Flink, Spark Cluster thực tế.

---

## IV. Leader & QA – Acceptance Checklist

### Exercise 1
- [ ] Nguồn dataset rõ ràng.
- [ ] Số liệu khảo sát thực tế.
- [ ] Đủ 5V.
- [ ] Access Patterns, Mutability và SLA.
- [ ] Kết luận Distribution có cơ sở.

### Exercise 2
- [ ] Đúng Listing 1.1.
- [ ] Hai chức năng mở rộng hoạt động đúng.
- [ ] Kiểm thử dữ liệu bất thường.
- [ ] Kết quả chạy chương trình.
- [ ] Code chạy lại được.

### Exercise 3
- [ ] Giải thích khả năng đáp ứng 50.000 events/s.
- [ ] Giải thích cảnh báo dưới 5 giây.
- [ ] Giải thích lưu trữ 2 năm.
- [ ] Sơ đồ và giải thích từng tầng.
- [ ] Phương án xử lý sự cố.

### Báo cáo & GitHub
- [ ] Thành viên hoàn thành Pull Request.
- [ ] Review và merge main.
- [ ] Tổng hợp báo cáo.
- [ ] Kiểm tra tài liệu tham khảo.
- [ ] Nghiệm thu trước khi nộp.

## V. Tổng kết phạm vi

| Nội dung | EX1 | EX2 | EX3 |
|---|---|---|---|
| Dataset thực tế | ✓ | — | — |
| Dataset mẫu | — | ✓ | — |
| PySpark | ✓ | ✓ | — |
| Tính workload | ✓ | — | ✓ |
| Phân tích 5V | ✓ | — | — |
| Vẽ kiến trúc | — | — | ✓ |
| Kiểm thử | ✓ | ✓ | — |
| Báo cáo | ✓ | ✓ | ✓ |

> Hướng dẫn dựa trên nội dung đã thống nhất. NYC Taxi, code khảo sát, công nghệ tham khảo và tiêu chí bàn giao là phương án của nhóm. Cần đối chiếu giáo trình gốc trang 50 nếu có. Các timestamp là dữ liệu mẫu nhóm đã chuẩn bị.
