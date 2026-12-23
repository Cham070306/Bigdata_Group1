# BIG DATA — HOMEWORK 2

**Distributed Systems Foundations I — Lecture 03**

## Mục lục

- [Hướng dẫn chung](#hướng-dẫn-chung) · [Phân công](#phân-công-nhiệm-vụ) · [Git](#git-workflow) · [Môi trường](#thiết-lập-môi-trường)
- **Hướng dẫn từng Exercise**
  - [Exercise 1 — Quorum Calculator](#exercise-1--quorum-calculator)
  - [Exercise 2 — Failure Scenario](#exercise-2--failure-scenario)
  - [Exercise 3 — Consistent Hashing](#exercise-3--consistent-hashing)
  - [Exercise 4 — Raft Reading](#exercise-4--raft-reading)
- [Quy chuẩn sản phẩm và bàn giao](#quy-chuẩn-sản-phẩm-và-bàn-giao) · [Tài liệu tham khảo](#tài-liệu-tham-khảo)

---

## Hướng dẫn chung

### Tổng quan bài tập

Homework 2 tập trung vào bốn nội dung của hệ thống phân tán: Quorum, Failure Handling, Consistent Hashing và Raft Consensus.

| Exercise | Nhiệm vụ | Phạm vi thực hiện của nhóm |
| --- | --- | --- |
| Exercise 1 — Quorum Calculator | Tính toán quorum và availability | 249 trường hợp, 4 nhóm phân tích, CSV, unit test |
| Exercise 2 — Failure Scenario | Phân tích mất ACK và safe retry | 2 Sequence Diagram, idempotency-key scheme |
| Exercise 3 — Consistent Hashing | Đo tỷ lệ keys di chuyển khi thêm node | 3 thực nghiệm, 2 CSV, 2 biểu đồ, unit test |
| Exercise 4 — Raft Reading | Giải thích hai invariant của Raft | Phân tích safety và 1 sơ đồ Leader Failover |

**Yêu cầu nộp bài của giảng viên:** Báo cáo PDF tối đa 4 trang và source code của Exercise 1, Exercise 3. Hoàn thành trước Lecture 04 (Lecture 03, slide 35).

| Tiêu chí | Trọng số |
| --- | ---: |
| Correctness — Tính chính xác | 50% |
| Analysis of trade-offs — Phân tích đánh đổi | 30% |
| Clarity — Tính rõ ràng | 20% |

CSV, unit test, biểu đồ, sơ đồ thứ hai ở Exercise 2 và file nguồn Draw.io là tiêu chuẩn bổ sung của nhóm. Trưởng nhóm sẽ tổng hợp PDF sau khi nghiệm thu cả bốn bài.

### Phân công nhiệm vụ

| Thành viên | Nhiệm vụ | Branch | Phạm vi chỉnh sửa |
| --- | --- | --- | --- |
| Thành viên 1 | Quorum Calculator | `exercise_1` | `homework_2/exercise_1/` |
| Thành viên 2 | Failure Scenario | `exercise_2` | `homework_2/exercise_2/` |
| Thành viên 3 | Consistent Hashing | `exercise_3` | `homework_2/exercise_3/` |
| Thành viên 4 | Raft Reading | `exercise_4` | `homework_2/exercise_4/` |
| Trưởng nhóm | Review, tích hợp và tổng hợp báo cáo | `main` | Cấu hình chung của `homework_2/` |

Mỗi thành viên tự nghiên cứu, thực hiện, kiểm tra và phân tích bài mình phụ trách. Không chỉnh sửa Homework 1 hoặc công việc của người khác.

### Cấu trúc thư mục

#### Cấu trúc khởi tạo

```text
homework_2/
├── README.md
├── requirements.txt
├── .gitignore
├── assets/
│   ├── key-movement-template.svg
│   └── load-distribution-template.svg
├── exercise_1/
│   ├── README.md
│   ├── report.md
│   ├── quorum_calculator.py
│   ├── experiment.py
│   └── test_quorum.py
├── exercise_2/
│   ├── README.md
│   └── report.md
├── exercise_3/
│   ├── README.md
│   ├── report.md
│   ├── hash_ring.py
│   ├── experiment.py
│   ├── visualization.py
│   └── test_hash_ring.py
└── exercise_4/
    ├── README.md
    └── report.md
```

| File | Chức năng |
| --- | --- |
| `README.md` (chung) | Toàn bộ hướng dẫn thực hiện Homework 2 |
| `requirements.txt` | Danh sách thư viện Python cần cài đặt |
| `.gitignore` | Loại bỏ môi trường ảo, cache và file tạm khỏi Git |
| `assets/` | Hai hình minh họa bố cục biểu đồ dùng trong README chung; không phải kết quả của Exercise 3 |
| `exercise_N/README.md` | Giới thiệu ngắn, liên kết mục hướng dẫn chung, cách chạy hoặc mở sản phẩm sau khi hoàn thành |
| `exercise_N/report.md` | Nội dung thực tế thành viên đã thực hiện và phân tích |

Các file Python mới được khởi tạo rỗng; thành viên tự viết code. CSV, PNG, Draw.io và SVG chỉ được tạo khi có sản phẩm thực tế (xem cây thư mục bàn giao trong từng Exercise). Không tạo trước báo cáo PDF hoặc thư mục báo cáo chung.

### Git Workflow

Sử dụng bốn branch đã được tạo: `exercise_1`, `exercise_2`, `exercise_3`, `exercise_4`. Branch tích hợp là `main`.

```mermaid
flowchart TD
    M["main — Common structure"] --> E1["exercise_1"]
    M --> E2["exercise_2"]
    M --> E3["exercise_3"]
    M --> E4["exercise_4"]
    E1 --> P1["PR: Exercise 1"]
    E2 --> P2["PR: Exercise 2"]
    E3 --> P3["PR: Exercise 3"]
    E4 --> P4["PR: Exercise 4"]
    P1 --> R["Leader Review"]
    P2 --> R
    P3 --> R
    P4 --> R
    R --> I["Merge to main"]
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class M,I primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class E1,E2,E3,E4 process
    classDef output fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:1.2px
    class P1,P2,P3,P4 output
    classDef focus fill:#fff1d6,stroke:#b45309,color:#78350f,stroke-width:1.3px
    class R focus
```

#### Trưởng nhóm cập nhật cấu trúc lên main

Thực hiện từ thư mục gốc repository. Kiểm tra working tree trước khi chuyển branch; nếu có thay đổi đang làm dở, xử lý an toàn trước khi tiếp tục.

```bash
git status
git fetch origin
git switch main
git pull --ff-only origin main
```

Sau khi cấu trúc và tài liệu đã được khởi tạo, trưởng nhóm kiểm tra rồi tự commit:

```bash
git status
git diff
git add homework_2/
git diff --cached --stat
git diff --cached
git commit -m "chore(hw2): initialize homework structure"
git push origin main
```

Chỉ stage các file đã kiểm tra; nếu trong `homework_2/` có thay đổi không thuộc lần khởi tạo, stage từng file cần thiết thay vì toàn bộ thư mục. Codex không tự tạo/chuyển branch, stage, commit, push hoặc merge.

#### Clone repository (thành viên)

Nếu chưa có repository trên máy:

```bash
git clone https://github.com/Cham070306/Bigdata_Group1.git
cd Bigdata_Group1
```

Nếu đã làm Homework 1 trên repository này, sử dụng lại thư mục hiện tại.

#### Cập nhật main và đồng bộ branch được giao

Chờ trưởng nhóm push cấu trúc chung lên main trước khi đồng bộ.

```bash
git status
git fetch origin
git switch main
git pull --ff-only origin main
```

Ví dụ thành viên phụ trách Exercise 1:

```bash
git switch exercise_1
```

Nếu chưa có branch ở local, dùng lệnh sau thay thế lệnh switch trên:

```bash
git switch --track origin/exercise_1
```

Cập nhật branch và đồng bộ nội dung từ main:

```bash
git pull --ff-only origin exercise_1
git merge origin/main
git status
```

Các thành viên khác thay `exercise_1` bằng branch tương ứng. Nếu có conflict hoặc pull không fast-forward được, dừng lại, kiểm tra nội dung và trao đổi với trưởng nhóm; không tự reset, force push hoặc xóa nội dung để xử lý nhanh.

#### Commit và push

Thực hiện từ thư mục gốc repository:

```bash
git status
git add homework_2/exercise_1/
git diff --cached
git commit -m "feat(hw2-task1): implement quorum calculator"
git push origin exercise_1
```

| Commit message (ví dụ) | Mục đích |
| --- | --- |
| `feat(hw2-task1): implement calculator` | Thêm chức năng |
| `test(hw2-task1): add boundary cases` | Bổ sung kiểm thử |
| `docs(hw2-task2): add retry diagrams` | Cập nhật sơ đồ và tài liệu |
| `fix(hw2-task3): correct key mapping` | Sửa lỗi |
| `docs(hw2-task4): explain raft safety` | Cập nhật nội dung phân tích |
| `refactor(hw2-task3): simplify experiment` | Cải thiện cấu trúc code |

Không sử dụng `git add .` nếu chưa kiểm tra toàn bộ thay đổi. Commit theo nhóm thay đổi có ý nghĩa; không tạo commit giả.

#### Tạo Pull Request

1. Push sản phẩm lên branch được giao.
2. Truy cập [repository trên GitHub](https://github.com/Cham070306/Bigdata_Group1).
3. Tạo Pull Request với base là `main`, compare là branch của mình.
4. Kiểm tra Files changed: chỉ có nội dung thuộc Exercise được giao.
5. Mô tả ngắn công việc đã thực hiện, lệnh hoặc cách kiểm tra và vấn đề còn tồn tại nếu có.
6. Chờ trưởng nhóm review, chỉnh sửa nếu được yêu cầu. Thành viên không tự merge PR.

### Thiết lập môi trường

#### Công cụ

| Công cụ | Yêu cầu | Exercise |
| --- | --- | --- |
| [Git](https://git-scm.com/downloads) | Bắt buộc | Tất cả |
| [Python](https://www.python.org/downloads/) | 3.10 trở lên | 1, 3 |
| [Draw.io](https://app.diagrams.net/) | Web hoặc Desktop | 2, 4 |
| [VS Code](https://code.visualstudio.com/) | Khuyến nghị | Tất cả |

Kiểm tra Git bằng `git --version`. Exercise 2 và 4 không bắt buộc thiết lập Python.

#### Thư viện

Nội dung dự kiến của `requirements.txt`:

```text
matplotlib
pytest
```

| Standard Library | Chức năng |
| --- | --- |
| `argparse` | Xây dựng CLI |
| `itertools` | Sinh tổ hợp thực nghiệm |
| `csv` | Đọc và ghi CSV |
| `pathlib` | Quản lý đường dẫn |
| `hashlib` | Tạo giá trị hash |
| `bisect` | Tìm kiếm trên Hash Ring |
| `collections` | Thống kê phân phối keys |

Standard Library không cần cài đặt thêm. Matplotlib dùng cho biểu đồ Exercise 3; Pytest dùng kiểm thử Exercise 1 và 3. Có thể bổ sung thư viện nếu cần thiết về kỹ thuật và trao đổi với trưởng nhóm trước khi cập nhật cấu hình chung. Không cần Hadoop, Spark, Docker hoặc framework web cho bài tập này.

#### Cài đặt trên Windows

Từ thư mục gốc repository, sử dụng PowerShell:

```powershell
cd homework_2
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Nếu PowerShell không cho phép kích hoạt môi trường ảo, mở Command Prompt tại `homework_2/` và chạy:

```bat
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Hoặc gọi trực tiếp Python của môi trường ảo (không cần sửa chính sách bảo mật):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

#### Cài đặt trên macOS/Linux

```bash
cd homework_2
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

#### Kiểm tra môi trường

```bash
python -m pip check
python -m pytest --version
python -c "import matplotlib; print(matplotlib.__version__)"
```

Các lệnh Python trong phần hướng dẫn chi tiết được thực hiện từ `homework_2/` với môi trường ảo đã kích hoạt. Đây là giao diện lệnh dự kiến cần triển khai, chưa phải chương trình đã hoàn thành.

### Quy định chung

Code, tên biến, tên hàm, comment và nhãn kỹ thuật sử dụng tiếng Anh. Tài liệu hướng dẫn, caption và phân tích sử dụng tiếng Việt.

- Tuân thủ PEP 8; ưu tiên hàm đơn giản, type hints và docstrings khi có giá trị. Không thêm abstraction không cần thiết.
- Sử dụng UTF-8, đường dẫn tương đối hoặc `pathlib`. Không hardcode đường dẫn máy cá nhân.
- Không tạo kết quả, dữ liệu kiểm thử, hình ảnh hoặc tài liệu tham khảo giả. CSV và biểu đồ phải xuất phát từ chương trình thực tế.
- Không tạo file tổng kết AI, file tạm, backup, log không cần thiết; không lặp nội dung giữa README và report.
- Thành viên phải hiểu và giải thích được nội dung bàn giao.

---

## Hướng dẫn chi tiết từng Exercise

### Exercise 1 — Quorum Calculator

#### Yêu cầu đề bài

Xây dựng chương trình nhận N, R, W và xác định read quorum và write quorum có đảm bảo giao nhau hay không. Thử nghiệm N = 3, 5, 7 và phân tích availability khi 1–2 node gặp lỗi.

Phạm vi nhóm: 249 trường hợp, bốn nhóm cấu hình phân tích, một CSV, kiểm thử, CLI hai chế độ, không yêu cầu biểu đồ.

#### Kiến thức cần nắm

Trong hệ thống phân tán, dữ liệu có thể được lưu trên nhiều replica. Quorum xác định số replica tối thiểu cần phản hồi cho một thao tác.

| Ký hiệu | Ý nghĩa |
| --- | --- |
| `N` | Tổng số replica |
| `R` | Số replica cần phản hồi khi đọc |
| `W` | Số replica cần xác nhận khi ghi |
| `F` | Số replica gặp lỗi |
| `A` | Số replica còn hoạt động |

**Quorum Overlap.** Điều kiện đảm bảo mọi read quorum và write quorum luôn có ít nhất một replica chung:

$$R+W>N$$

Ví dụ N = 5, R = 3, W = 3: read quorum gồm A, B, C; write quorum gồm C, D, E. Hai quorum chia sẻ replica C.

```mermaid
flowchart LR
    R["Read quorum: R = 3"] --> A["Replica A"]
    R --> B["Replica B"]
    R --> C["Replica C — Shared"]
    W["Write quorum: W = 3"] --> C
    W --> D["Replica D"]
    W --> E["Replica E"]
    classDef read fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    classDef write fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    classDef shared fill:#fff1d6,stroke:#b45309,color:#78350f,stroke-width:1.3px
    class R,A,B read
    class W,D,E write
    class C shared
```

*Hình minh họa quorum overlap (không phải kết quả thực nghiệm).* Điều kiện này đảm bảo giao nhau về mặt tập hợp, không tự động đảm bảo linearizability; còn phụ thuộc vào read/write protocol, versioning và xử lý concurrent writes.

**Availability.** Số replica còn hoạt động:

$$A=N-F$$

| Thao tác | Điều kiện khả dụng |
| --- | --- |
| Read | $A\geq R$ |
| Write | $A\geq W$ |
| Both | $A\geq\max(R,W)$ |

**Fault Tolerance.** Số node lỗi tối đa có thể chịu được:

$$F_{\text{read}}=N-R$$

$$F_{\text{write}}=N-W$$

$$F_{\text{both}}=N-\max(R,W)$$

Các công thức xét mô hình đơn giản với tập replica cố định, node lỗi không phản hồi và các node còn lại có thể phục vụ yêu cầu, không xét thêm network partition hoặc Byzantine failure. Availability ở đây là điều kiện đủ số node hoạt động, không phải xác suất uptime.

#### Cấu trúc và nhiệm vụ từng file

```text
exercise_1/
├── README.md
├── report.md
├── quorum_calculator.py
├── experiment.py
├── test_quorum.py
└── quorum_results.csv
```

| File | Nhiệm vụ |
| --- | --- |
| `quorum_calculator.py` | Validation, tính quorum overlap, availability, fault tolerance và xử lý CLI |
| `experiment.py` | Sinh 249 tổ hợp, gọi calculator, lưu kết quả CSV |
| `test_quorum.py` | Kiểm thử công thức, đầu vào và trường hợp biên |
| `quorum_results.csv` | Kết quả được sinh từ thực nghiệm |
| `README.md` | Hướng dẫn chạy chương trình sau khi hoàn thành |
| `report.md` | Phương pháp, bảng kết quả và phân tích |

```mermaid
flowchart TD
    Q["quorum_calculator.py — Core logic"] --> E["experiment.py"]
    Q --> T["test_quorum.py"]
    E --> C["quorum_results.csv"]
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class Q primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class E process
    classDef output fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:1.2px
    class C output
    classDef focus fill:#fff1d6,stroke:#b45309,color:#78350f,stroke-width:1.3px
    class T focus
```

Logic tính toán chỉ triển khai ở calculator; experiment và test sử dụng lại các chức năng này.

#### Hướng dẫn thực hiện

##### Bước 1. Xây dựng Quorum Calculator

File: `quorum_calculator.py`. Đọc phần Quorum của Lecture 03 (slide 22–23). Ưu tiên các hàm đơn giản, không cần class nếu bài toán không yêu cầu.

| Hàm gợi ý | Trách nhiệm |
| --- | --- |
| `validate_inputs()` | Kiểm tra N, R, W, F |
| `check_overlap()` | Kiểm tra quorum overlap |
| `check_availability()` | Xác định khả năng đọc và ghi |
| `calculate_fault_tolerance()` | Tính khả năng chịu lỗi |
| `main()` | Xử lý CLI |

Tên hàm mang tính gợi ý. Tách logic tính toán khỏi nhập/xuất để kiểm thử độc lập.

Validation: N là số nguyên dương; R và W là số nguyên từ 1 đến N; F là số nguyên từ 0 đến N. Không loại bỏ cấu hình không thỏa mãn overlap vì đây là nhóm đối chứng hợp lệ.

##### Bước 2. Xây dựng CLI

Sử dụng `argparse` hoặc phương pháp phù hợp. Hỗ trợ nhập tương tác:

```bash
python -m exercise_1.quorum_calculator
```

Ví dụ dữ liệu người dùng nhập:

```text
Number of replicas (N): 5
Read quorum (R): 3
Write quorum (W): 3
Failed nodes: 1
```

Hỗ trợ truyền tham số trực tiếp:

```bash
python -m exercise_1.quorum_calculator --n 5 --r 3 --w 3 --failed-nodes 1
```

Định dạng đầu ra dự kiến (chương trình tự tính các giá trị):

```text
QUORUM ANALYSIS
Total replicas:
Active replicas:
Read quorum:
Write quorum:
Failed nodes:

Quorum overlap:
Read available:
Write available:
Both available:

Maximum read failures:
Maximum write failures:
Maximum failures for both:
```

Thông báo rõ khi tham số không hợp lệ. Không hardcode kết quả.

##### Bước 3. Thiết kế thực nghiệm

File: `experiment.py`. Khảo sát toàn bộ các tổ hợp hợp lệ; F = 0 làm baseline.

| N | R | W | F | Số trường hợp |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 1–3 | 1–3 | 0, 1, 2 | 27 |
| 5 | 1–5 | 1–5 | 0, 1, 2 | 75 |
| 7 | 1–7 | 1–7 | 0, 1, 2 | 147 |
|  |  |  | Tổng | **249** |

$$3(3^2+5^2+7^2)=249$$

Dùng vòng lặp hoặc `itertools.product()` để sinh tổ hợp, gọi các hàm trong calculator, thu thập kết quả và ghi CSV. Không viết lại công thức trong experiment.

##### Bước 4. Xuất CSV

File: `quorum_results.csv`.

```csv
n,r,w,failed_nodes,active_nodes,overlap,read_available,write_available,both_available,max_read_failures,max_write_failures,max_both_failures
```

| Column | Kiểu dữ liệu | Nội dung |
| --- | --- | --- |
| `n` | Integer | Tổng replica |
| `r` | Integer | Read quorum |
| `w` | Integer | Write quorum |
| `failed_nodes` | Integer | Số node lỗi |
| `active_nodes` | Integer | Số node hoạt động |
| `overlap` | Boolean | Đảm bảo quorum giao nhau |
| `read_available` | Boolean | Khả năng đọc |
| `write_available` | Boolean | Khả năng ghi |
| `both_available` | Boolean | Khả năng đọc và ghi |
| `max_read_failures` | Integer | Khả năng chịu lỗi khi đọc |
| `max_write_failures` | Integer | Khả năng chịu lỗi khi ghi |
| `max_both_failures` | Integer | Khả năng chịu lỗi cho cả hai |

Đúng 249 dòng dữ liệu, không tính header; mỗi tổ hợp (n, r, w, failed_nodes) xuất hiện đúng một lần. Dùng True/False nhất quán, không có giá trị thiếu.

##### Bước 5. Kiểm thử và tái lập

File: `test_quorum.py`. Sử dụng Pytest.

| Nhóm kiểm thử | Trường hợp |
| --- | --- |
| Validation | N bằng 0, tham số âm, không nguyên, R/W vượt N, R/W bằng 0, F vượt N |
| Overlap | R + W bằng N và lớn hơn N |
| Availability | Không lỗi, một lỗi, hai lỗi; số node hoạt động vừa đủ hoặc không đủ quorum |
| Fault tolerance | Giới hạn số node lỗi của từng thao tác |
| Experiment | Đủ 249 trường hợp, không trùng lặp, giá trị khớp với quy tắc |

```bash
python -m pytest exercise_1/test_quorum.py -v
python -m exercise_1.experiment
```

Chạy chính thức rồi chạy lại để kiểm tra tính tái lập, so sánh CSV hai lần chạy. Không thay đổi dữ liệu thủ công.

#### Phương pháp phân tích kết quả

Không cần đưa toàn bộ 249 dòng vào report. Trích xuất bốn nhóm cấu hình đại diện ở mỗi N (các N trong bài đều lẻ):

| Nhóm | Cấu hình | Mục đích |
| --- | --- | --- |
| Read-optimized | R = 1, W = N | Ưu tiên đọc |
| Write-optimized | R = N, W = 1 | Ưu tiên ghi |
| Balanced Majority | R = W = (N + 1)/2 | Cân bằng đọc và ghi |
| Non-overlapping | R = W = (N − 1)/2 | Đối chứng overlap và availability |

Hoàn thiện bảng từ CSV thực tế:

| Group | N | R | W | Overlap | F=0 | F=1 | F=2 |
| --- | ---: | ---: | ---: | --- | --- | --- | --- |
| Read-optimized | 3 | 1 | 3 |  |  |  |  |
| Write-optimized | 3 | 3 | 1 |  |  |  |  |
| Balanced | 3 | 2 | 2 |  |  |  |  |
| Non-overlapping | 3 | 1 | 1 |  |  |  |  |
| Read-optimized | 5 | 1 | 5 |  |  |  |  |
| Write-optimized | 5 | 5 | 1 |  |  |  |  |
| Balanced | 5 | 3 | 3 |  |  |  |  |
| Non-overlapping | 5 | 2 | 2 |  |  |  |  |
| Read-optimized | 7 | 1 | 7 |  |  |  |  |
| Write-optimized | 7 | 7 | 1 |  |  |  |  |
| Balanced | 7 | 4 | 4 |  |  |  |  |
| Non-overlapping | 7 | 3 | 3 |  |  |  |  |

Quy ước: RW — đọc và ghi được; R — chỉ đọc; W — chỉ ghi; — không đọc và không ghi được.

Phân tích ảnh hưởng của node failure và replication factor, đánh đổi giữa read/write quorum, ưu nhược điểm của balanced quorum và rủi ro khi không đảm bảo overlap dù vẫn đọc/ghi được. Nêu rõ giới hạn mô hình và không tuyên bố đã đo latency hoặc throughput.

#### Nội dung report.md

```markdown
# Exercise 1 — Quorum Calculator
Thành viên:

## Cách thực hiện
## Kết quả thực nghiệm
## Phân tích kết quả và trade-offs
## Kết luận
## Tài liệu tham khảo
```

Trình bày ngắn gọn công thức, phương pháp, bảng 12 cấu hình, kết quả kiểm thử và phân tích bốn nhóm. Kết luận trả lời yêu cầu giảng viên. Đính kèm `[quorum_results.csv](./quorum_results.csv)`.

#### Checklist nghiệm thu

- [ ] Calculator xử lý đúng đầu vào, overlap, availability và fault tolerance.
- [ ] CLI hỗ trợ cả hai chế độ.
- [ ] CSV đủ 249 trường hợp duy nhất; chạy lại cho kết quả giống nhau.
- [ ] Unit test kiểm tra các trường hợp thông thường và biên, chạy thành công thực tế.
- [ ] Bảng kết quả đủ bốn nhóm và ba giá trị N.
- [ ] Phân tích trade-off, giới hạn của overlap và mô hình availability.
- [ ] Có hướng dẫn chạy và report.md hoàn chỉnh.

---

---

### Exercise 2 — Failure Scenario

#### Yêu cầu đề bài

Vẽ Sequence Diagram mô tả client gửi write request, server commit thành công nhưng ACK bị mất. Đề xuất idempotency-key scheme để retry an toàn.

Nhóm thực hiện hai Sequence Diagram: Unsafe Retry và Safe Retry. Không yêu cầu viết chương trình mô phỏng hoặc triển khai hệ thống thanh toán.

#### Kiến thức cần nắm

Trong hệ thống phân tán, timeout không đồng nghĩa với thao tác thất bại. Server có thể chưa nhận request, đang xử lý hoặc đã xử lý thành công nhưng response bị mất.

| Khái niệm | Nội dung |
| --- | --- |
| Partial Failure | Một phần hệ thống gặp lỗi |
| ACK | Phản hồi xác nhận |
| Timeout | Client không nhận phản hồi đúng thời hạn |
| Retry | Gửi lại request |
| Duplicate Execution | Một thao tác nghiệp vụ bị thực hiện nhiều lần |
| Idempotency | Lặp lại một logical operation mà không tạo thêm tác động ngoài mong muốn |
| Atomicity | Các thay đổi trong một transaction được thực hiện toàn bộ hoặc không thực hiện |

Đọc Lecture 03, slide 6–8 và Appendix B, Lab 3 nếu có giáo trình.

#### Cấu trúc và nhiệm vụ từng file

```text
exercise_2/
├── README.md
├── report.md
├── unsafe_retry.drawio
├── unsafe_retry.svg
├── safe_retry.drawio
└── safe_retry.svg
```

| File | Nhiệm vụ |
| --- | --- |
| `unsafe_retry.drawio` | Sơ đồ nguồn mô tả failure và hậu quả retry thông thường |
| `unsafe_retry.svg` | Bản xuất vector của Unsafe Retry |
| `safe_retry.drawio` | Sơ đồ nguồn mô tả giải pháp idempotency key |
| `safe_retry.svg` | Bản xuất vector của Safe Retry |
| `README.md` | Giới thiệu sản phẩm và cách mở sơ đồ |
| `report.md` | Phân tích tình huống, giải pháp và link Draw.io |

#### Hướng dẫn thực hiện

##### Bước 1. Xác định tình huống

Sử dụng ví dụ thanh toán trong Lecture 03, slide 6.

| Thông tin | Giá trị |
| --- | --- |
| Order ID | #881 |
| Payment amount | 100.000 VND |
| Client timeout | 2 giây |
| Failure | ACK bị mất sau commit |
| Risk | Thanh toán trùng lặp |

| Actor | Vai trò |
| --- | --- |
| Client | Gửi yêu cầu thanh toán |
| Payment Service | Tiếp nhận và xử lý request |
| Database | Lưu giao dịch và trạng thái liên quan |

Giữ nguyên tình huống và actor trong cả hai sơ đồ để có thể so sánh trực tiếp.

##### Bước 2. Phân tích và vẽ Unsafe Retry

File: `unsafe_retry.drawio`.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Payment Service
    participant D as Database
    C->>S: Pay order #881
    S->>D: Write payment
    D-->>S: Commit success
    S--xC: Lost ACK
    Note over C: Timeout (2s)
    Note over S,D: Payment committed before ACK loss
    Note over C,D: Member completes the retry sequence
```

*Hình minh họa phần đầu của failure scenario.* Thành viên tự hoàn thiện message retry, cách server xử lý lần hai và hậu quả nếu không nhận diện request trùng. Phân biệt trạng thái thực tế ở server với những gì client biết.

##### Bước 3. Thiết kế Idempotency-Key Scheme

Gắn mỗi logical payment request với một key duy nhất; retry của cùng thao tác cần sử dụng lại key đó.

| Field gợi ý | Chức năng |
| --- | --- |
| `idempotency_key` | Nhận diện logical request |
| `request_hash` | Kiểm tra nội dung request |
| `status` | Trạng thái xử lý |
| `response` | Kết quả đã tạo |
| `created_at` | Thời điểm tạo bản ghi |

Không cần triển khai database thật. Tự giải thích cách tạo key, phạm vi duy nhất, nhận diện duplicate request và quản lý kết quả đã xử lý.

##### Bước 4. Phân tích các trường hợp biên

Chỉ kiểm tra key tồn tại hay không chưa đủ để chứng minh retry an toàn.

| Trường hợp | Nội dung cần nghiên cứu |
| --- | --- |
| Retry sau commit | Ngăn side effect được thực hiện lần hai |
| Concurrent requests | Hai request cùng key đến đồng thời |
| Server restart | Duy trì thông tin idempotency sau restart |
| Different payload | Cùng key nhưng nội dung request khác nhau |
| Partial transaction | Giao dịch và bản ghi idempotency phải nhất quán |
| External payment provider | Side effect nằm ngoài database transaction |
| Key expiration | Giới hạn bảo vệ khi key hết thời hạn lưu |

Nghiên cứu unique constraint, durable storage, request fingerprint và transaction atomicity.

Nếu payment và bản ghi idempotency cùng nằm trong một transaction thì nghiên cứu cách lưu chúng nguyên tử. Nếu gọi external payment provider, cần xét thêm idempotency hoặc reconciliation ở provider. Không mặc định database transaction bao phủ mọi side effect bên ngoài.

##### Bước 5. Vẽ Safe Retry

File: `safe_retry.drawio`. Sử dụng giải pháp đã nghiên cứu.

| Unsafe Retry | Safe Retry |
| --- | --- |
| Request ban đầu | Request ban đầu có định danh |
| Commit | Commit và quản lý trạng thái |
| Lost ACK | Lost ACK |
| Timeout | Timeout |
| Retry | Retry cùng logical request |
| Duplicate execution risk | Cơ chế ngăn duplicate execution |

Sơ đồ phải thể hiện request ban đầu, định danh, commit, mất ACK, timeout, retry và xử lý request đã thực hiện. Có thể dùng UML `alt` fragment để biểu diễn nhánh request mới, request trùng hoặc lỗi. Không thay đổi failure scenario giữa hai sơ đồ.

##### Bước 6. Xuất và chia sẻ sơ đồ

Sử dụng [Draw.io](https://app.diagrams.net/), thư viện UML hoặc UML 2.5.

| Thành phần | Yêu cầu |
| --- | --- |
| Lifeline | Đường dọc nét đứt |
| Request | Mũi tên đúng hướng |
| Response | Có thể dùng nét đứt |
| Lost ACK | Ký hiệu mất message rõ ràng |
| Commit | Đúng thời điểm |
| Timeout | Đặt phía client |
| Nhãn | Tiếng Anh |

Lưu file nguồn .drawio và xuất SVG qua File → Export as → SVG. Lưu nguồn trên dịch vụ hỗ trợ chia sẻ, ví dụ Google Drive; cấp quyền chỉnh sửa cho trưởng nhóm, sao chép link mở đúng sơ đồ và kiểm tra quyền trước khi bàn giao. Không cần cấp quyền công khai.

#### Phân tích kết quả

So sánh Unsafe Retry và Safe Retry về nguyên nhân duplicate execution, tính đúng đắn của cơ chế nhận diện request, chi phí lưu trữ và kiểm tra key, xử lý concurrency, thời hạn lưu key và transaction boundary. Nêu giả định, giới hạn và điều kiện để giải pháp an toàn. Không khẳng định idempotency key tự động đảm bảo exactly-once semantics trong mọi hệ thống.

#### Nội dung report.md

```markdown
# Exercise 2 — Failure Scenario
Thành viên:

## Tình huống nghiên cứu

## Unsafe Retry
- Draw.io: [Link chỉnh sửa](URL_THUC_TE)
- Source: [unsafe_retry.drawio](./unsafe_retry.drawio)

![Unsafe Retry](./unsafe_retry.svg)

## Safe Retry
- Draw.io: [Link chỉnh sửa](URL_THUC_TE)
- Source: [safe_retry.drawio](./safe_retry.drawio)

![Safe Retry](./safe_retry.svg)

## Giải pháp và phân tích trade-offs
## Kết luận và tài liệu tham khảo
```

Giải thích cả hai sơ đồ và các trường hợp biên. Thay URL_THUC_TE bằng link mở đúng sơ đồ với quyền chỉnh sửa cho trưởng nhóm; không dùng link trang chủ Draw.io.

#### Checklist nghiệm thu

- [ ] Hai Sequence Diagram cùng failure scenario, thể hiện đúng commit, lost ACK, timeout và retry.
- [ ] Giải thích được duplicate execution và idempotency-key scheme.
- [ ] Phân tích concurrency, durability, atomicity, different payload và các giới hạn.
- [ ] Hai file .drawio mở được, hai SVG đúng nội dung và hiển thị đầy đủ.
- [ ] Hai link Draw.io mở được và trưởng nhóm có quyền chỉnh sửa.
- [ ] report.md có diễn giải, trade-off và kết luận.

---

---

### Exercise 3 — Consistent Hashing

#### Yêu cầu đề bài

Chạy thuật toán Consistent Hashing trong Listing 2.1 của Lecture 03 (slide 16) với 10.000 keys. Thêm physical node thứ tư, đo tỷ lệ keys di chuyển và lặp lại với 1, 8, 64 virtual nodes.

Ngoài movement rate, nhóm phân tích load distribution và Imbalance Ratio, thực hiện kiểm thử và tạo hai biểu đồ.

#### Kiến thức cần nắm

Consistent Hashing tổ chức node và key trên một không gian hash dạng vòng. Mỗi key được ánh xạ đến vị trí node kế tiếp theo chiều kim đồng hồ (bao gồm vị trí trùng chính xác với hash của key). Khi thêm node mới mà vị trí các node cũ không đổi, chỉ những keys thuộc vùng mới được node đó tiếp quản cần thay đổi owner.

```mermaid
flowchart LR
    subgraph Before["Before — 3 physical nodes"]
        direction TB
        A1["A"] --> B1["B"] --> C1["C"] --> A1
    end
    Before -->|"Add node D"| After
    subgraph After["After — 4 physical nodes"]
        direction TB
        A2["A"] --> D2["D"] --> B2["B"] --> C2["C"] --> A2
    end
    classDef nodeA fill:#1e3a5f,stroke:#1e3a5f,color:#ffffff
    class A1,A2 nodeA
    classDef nodeB fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    class B1,B2 nodeB
    classDef nodeC fill:#0f766e,stroke:#115e59,color:#ffffff
    class C1,C2 nodeC
    classDef nodeD fill:#b45309,stroke:#92400e,color:#ffffff
    class D2 nodeD
```

*Hình minh họa Hash Ring: thứ tự theo chiều mũi tên. Khi D được thêm giữa A và B, vùng từ sau A đến D chuyển từ B sang D. Các vị trí chỉ là minh họa, không phải kết quả hash thực tế.*

| Khái niệm | Ý nghĩa |
| --- | --- |
| Hash Ring | Không gian hash dạng vòng |
| Physical Node | Node thực tế sở hữu dữ liệu |
| Virtual Node | Vị trí đại diện cho physical node trên ring |
| Key Ownership | Node chịu trách nhiệm cho một key |
| Wrap-around | Quay về đầu ring khi vượt vị trí cuối |
| Scale-out | Bổ sung node vào hệ thống |

Virtual nodes phân tán các vị trí đại diện của physical node trên ring, từ đó có thể cải thiện cân bằng dữ liệu. Số virtual nodes là số vị trí cho mỗi physical node, không phải số máy thật.

```mermaid
flowchart LR
    subgraph Physical["Physical nodes"]
        A["Node A"]
        B["Node B"]
        C["Node C"]
    end
    subgraph Vnodes["Example: 4 virtual nodes per node"]
        VA["A#0 · A#1 · A#2 · A#3"]
        VB["B#0 · B#1 · B#2 · B#3"]
        VC["C#0 · C#1 · C#2 · C#3"]
    end
    A --> VA
    B --> VB
    C --> VC
    classDef nodeA fill:#1e3a5f,stroke:#1e3a5f,color:#ffffff
    class A,VA nodeA
    classDef nodeB fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    class B,VB nodeB
    classDef nodeC fill:#0f766e,stroke:#115e59,color:#ffffff
    class C,VC nodeC
```

*Minh họa mối quan hệ physical node và virtual nodes, không phải cấu hình thực nghiệm yêu cầu.*

Movement rate đo tỷ lệ keys thay đổi owner; load distribution đo mức phân phối keys giữa các node. Ít keys di chuyển không đồng nghĩa với phân phối tải tốt.

#### Cấu trúc và nhiệm vụ từng file

```text
exercise_3/
├── README.md
├── report.md
├── hash_ring.py
├── experiment.py
├── visualization.py
├── test_hash_ring.py
├── hashing_results.csv
├── distribution_results.csv
├── key_movement.png
└── load_distribution.png
```

| File | Nhiệm vụ |
| --- | --- |
| `hash_ring.py` | Triển khai thuật toán HashRing theo Listing 2.1 |
| `experiment.py` | Tạo keys, chạy ba thực nghiệm, tính chỉ số và xuất CSV |
| `visualization.py` | Đọc CSV và tạo hai biểu đồ |
| `test_hash_ring.py` | Kiểm thử hashing, ownership, wrap-around và key movement |
| `hashing_results.csv` | Tổng hợp movement rate và Imbalance Ratio |
| `distribution_results.csv` | Phân phối keys của từng node |
| `key_movement.png` | Biểu đồ tỷ lệ keys di chuyển |
| `load_distribution.png` | Biểu đồ phân phối keys Before/After |
| `README.md` | Hướng dẫn chạy chương trình |
| `report.md` | Phương pháp, kết quả và phân tích |

```mermaid
flowchart TD
    H["hash_ring.py"] --> E["experiment.py"]
    H --> T["test_hash_ring.py"]
    E --> A["hashing_results.csv"]
    E --> B["distribution_results.csv"]
    A --> V["visualization.py"]
    B --> V
    V --> K["key_movement.png"]
    V --> L["load_distribution.png"]
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class H primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class E,V process
    classDef output fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:1.2px
    class A,B,K,L output
    classDef focus fill:#fff1d6,stroke:#b45309,color:#78350f,stroke-width:1.3px
    class T focus
```

Thuật toán, thực nghiệm và trực quan hóa tách riêng để dễ kiểm tra, tái sử dụng. Visualization phải đọc kết quả của experiment thay vì tự tạo số liệu.

#### Hướng dẫn thực hiện

##### Bước 1. Triển khai HashRing

File: `hash_ring.py`. Đọc Listing 2.1 trong Lecture 03 và triển khai class `HashRing`.

| Thành phần | Trách nhiệm |
| --- | --- |
| `__init__()` | Khởi tạo số virtual nodes và cấu trúc ring |
| `_hash()` | Chuyển chuỗi thành vị trí hash |
| `add_node()` | Bổ sung các virtual nodes của physical node |
| `locate()` | Xác định physical owner của key |
| `points` | Danh sách vị trí hash đã sắp xếp |
| `owners` | Ánh xạ từ vị trí hash đến physical node |
| `vn` | Số virtual nodes trên mỗi physical node |

Giữ nguyên các đặc điểm của Listing 2.1:

- Hash function sử dụng SHA-256, dữ liệu đầu vào là chuỗi được encode.
- Dùng 8 byte đầu của digest, chuyển thành số nguyên 64-bit theo big-endian.
- Virtual-node identifier có dạng `node-name#index`, index bắt đầu từ 0.
- Các vị trí hash được lưu theo thứ tự tăng dần.
- Tìm vị trí đầu tiên lớn hơn hoặc bằng hash(key) bằng `bisect_left`.
- Xử lý wrap-around về phần tử đầu nếu vượt vị trí cuối.

Không thay bằng Hash Modulo hay Python `hash()`. Có thể bổ sung validation cho ring rỗng, số virtual nodes không hợp lệ, node trùng hoặc hash-position collision, nhưng phải giải thích và giữ đúng bản chất Listing 2.1.

##### Bước 2. Chuẩn bị dữ liệu

File: `experiment.py`. Sinh đúng 10.000 Vehicle IDs duy nhất, cố định:

```text
veh-00001
veh-00002
veh-00003
...
veh-10000
```

Không cần dataset ngoài hoặc random seed. Tên physical nodes:

```text
Initial nodes:
    node-a
    node-b
    node-c

Added node:
    node-d
```

Giữ nguyên tập keys, thứ tự thêm node và tên node trong mọi thực nghiệm.

##### Bước 3. Thiết kế thực nghiệm

| Experiment | Virtual nodes/node | Before | After | Keys |
| --- | ---: | ---: | ---: | ---: |
| E01 | 1 | 3 | 4 | 10.000 |
| E02 | 8 | 3 | 4 | 10.000 |
| E03 | 64 | 3 | 4 | 10.000 |

| Virtual nodes/node | Vị trí ring Before | Vị trí ring After |
| ---: | ---: | ---: |
| 1 | 3 | 4 |
| 8 | 24 | 32 |
| 64 | 192 | 256 |

Số vị trí trên là theo thiết kế, giả định không có va chạm vị trí hash.

| Loại biến | Nội dung |
| --- | --- |
| Independent variable | Số virtual nodes |
| Dependent variables | Movement rate, load distribution, imbalance |
| Controlled variables | Bộ keys, tên node, hash function, thuật toán, thứ tự thêm node |

Mỗi thực nghiệm sử dụng một Hash Ring mới. Quy trình:

```mermaid
flowchart TD
    A["Initialize a new Hash Ring"] --> B["Add node-a, node-b, node-c"]
    B --> C["Map 10,000 keys — Before"]
    C --> D["Add node-d"]
    D --> E["Map the same 10,000 keys — After"]
    E --> F["Compare physical owners"]
    F --> G["Calculate metrics"]
    G --> H["Export aggregated CSV"]
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class A,B primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class C,E,F,G process
    classDef focus fill:#fff1d6,stroke:#b45309,color:#78350f,stroke-width:1.3px
    class D focus
    classDef output fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:1.2px
    class H output
```

1. Khởi tạo Hash Ring với số virtual nodes tương ứng.
2. Thêm node-a, node-b và node-c.
3. Xác định owner của toàn bộ 10.000 keys, lưu mapping Before.
4. Thêm node-d, giữ nguyên vị trí hash của các node cũ.
5. Xác định lại owner của cùng tập keys, lưu mapping After.
6. So sánh hai mapping, xác định keys thay đổi physical owner.
7. Tính các chỉ số, ghi kết quả tổng hợp.

Giữ mapping trong bộ nhớ; không tạo file chứa toàn bộ mapping thô.

##### Bước 4. Tính các chỉ số

**Movement Rate.** Một key được xem là moved khi physical owner trước và sau scale-out khác nhau.

$$\text{Movement Rate}=\frac{\text{Moved Keys}}{\text{Total Keys}}\times100\%$$

Unchanged keys là số keys giữ nguyên owner. Moved keys + Unchanged keys = Total keys.

**Load Distribution.**

$$\text{Key Percentage}_i=\frac{L_i}{K}\times100\%$$

Trong đó $L_i$ là số keys thuộc node i và K là tổng số keys.

**Imbalance Ratio.**

$$\text{Average Load}=\frac{K}{N}$$

$$\text{Imbalance Ratio}=\frac{\max(L_1,L_2,\ldots,L_N)}{K/N}$$

Tính riêng cho Before (N = 3) và After (N = 4), bao gồm cả node có 0 keys. Ratio bằng 1 biểu thị phân phối hoàn toàn cân bằng; càng gần 1 thì tải cực đại càng gần tải trung bình. Trong bài này, load đại diện bằng số lượng keys, không phải CPU, RAM hay request throughput.

**Giá trị tham chiếu lý tưởng.** Khi thêm node thứ tư vào cụm ba node có năng lực như nhau, nếu phân phối cân bằng thì tỷ lệ keys mới thuộc node D kỳ vọng khoảng 1/4 = 25%.

| Trạng thái | Physical nodes | Keys/node trung bình |
| --- | ---: | ---: |
| Before | 3 | 3.333,33 |
| After | 4 | 2.500 |

25% là mức tham chiếu lý thuyết trong điều kiện phân phối cân bằng, không phải kết quả bắt buộc. Mức trung bình trước scale-out có thể không phân bổ chính xác thành số nguyên.

##### Bước 5. Xuất CSV

File `hashing_results.csv`:

```csv
virtual_nodes,total_keys,initial_nodes,final_nodes,moved_keys,unchanged_keys,movement_rate,imbalance_before,imbalance_after
```

| Column | Nội dung |
| --- | --- |
| `virtual_nodes` | Số virtual nodes trên mỗi physical node |
| `total_keys` | Tổng số keys |
| `initial_nodes` | Số node ban đầu |
| `final_nodes` | Số node sau scale-out |
| `moved_keys` | Số keys thay đổi owner |
| `unchanged_keys` | Số keys giữ nguyên owner |
| `movement_rate` | Tỷ lệ keys di chuyển (%) |
| `imbalance_before` | Imbalance Ratio trước scale-out |
| `imbalance_after` | Imbalance Ratio sau scale-out |

Có đúng 3 dòng dữ liệu, không tính header.

File `distribution_results.csv`:

```csv
virtual_nodes,stage,node,key_count,key_percentage
```

| Column | Nội dung |
| --- | --- |
| `virtual_nodes` | Số virtual nodes/node |
| `stage` | Before hoặc After |
| `node` | Tên physical node |
| `key_count` | Số keys thuộc node |
| `key_percentage` | Tỷ lệ keys thuộc node (%) |

Có đúng 21 dòng dữ liệu, không tính header: $3\times(3+4)=21$. Ghi nhận cả node có 0 keys. Phần trăm dùng thang 0–100, giữ độ chính xác khi lưu CSV; làm tròn khi hiển thị.

##### Bước 6. Trực quan hóa kết quả

File: `visualization.py`. Dùng Matplotlib đọc trực tiếp hai CSV; không nhập lại số liệu bằng tay.

**Key Movement Rate — Bar Chart**

| Thành phần | Yêu cầu |
| --- | --- |
| Loại biểu đồ | Bar Chart |
| Trục X | Virtual nodes: 1, 8, 64 |
| Trục Y | Movement Rate (%), bắt đầu từ 0 |
| Đường tham chiếu | 25% (Ideal reference) |
| Nhãn dữ liệu | Giá trị thực tế trên mỗi cột |
| File xuất | `key_movement.png` |

Khung bố cục dự kiến:

![Khung biểu đồ Key Movement Rate, ba cấu hình virtual nodes 1, 8 và 64, đường tham chiếu 25%; chưa có kết quả thực nghiệm](assets/key-movement-template.svg)

*Vùng nét đứt chỉ là vị trí dự kiến của các cột; chiều cao không phải số liệu. Thành viên điền kết quả thực tế từ CSV, không sử dụng giá trị giả để tạo hình.*

**Load Distribution — 100% Stacked Bar Chart**

| Thành phần | Yêu cầu |
| --- | --- |
| Loại biểu đồ | 100% Stacked Bar Chart |
| Nhóm dữ liệu | Before và After |
| Số thanh | 3 thanh mỗi nhóm |
| Phân đoạn | Tỷ lệ keys thuộc từng physical node |
| Trục tỷ lệ | 0–100% |
| File xuất | `load_distribution.png` |

![Khung biểu đồ Load Distribution 100% Stacked Bar, hai nhóm Before và After, mỗi nhóm ba cấu hình VN 1, 8, 64; chú giải màu Node A, B, C, D](assets/load-distribution-template.svg)

*Khung Stacked Bar 100%. Chiều dài từng phân đoạn lấy từ CSV theo tỷ lệ keys thật của mỗi node. Các thanh trên chưa biểu diễn tỷ lệ của từng node.*

Màu node nhất quán:

| Node | Màu |
| --- | --- |
| Node A | Navy — `#1E3A5F` |
| Node B | Blue — `#2563EB` |
| Node C | Teal — `#0F766E` |
| Node D | Amber — `#B45309` |

Mỗi thanh có tổng tỷ lệ 100% trước khi làm tròn. Khi có phần rất nhỏ, ưu tiên nhãn đọc được và legend rõ ràng thay vì ép chèn nhãn. Xuất PNG 300 DPI, có tiêu đề, đơn vị, legend.

##### Bước 7. Kiểm thử và kiểm chứng

File: `test_hash_ring.py`.

| Nội dung | Điều kiện kiểm tra |
| --- | --- |
| Hash determinism | Cùng đầu vào cho cùng hash |
| Ownership | Mỗi key có đúng một owner |
| Wrap-around | Tìm đúng owner khi vượt vị trí cuối ring |
| Virtual nodes | Số vị trí tương ứng cấu hình nếu không có collision |
| Invalid input | Kiểm tra ring rỗng, virtual nodes không hợp lệ và trường hợp phù hợp khác |
| Total keys | Đúng 10.000 keys duy nhất |
| Distribution | Tổng keys Before và After đều bằng 10.000 |
| Movement | Moved + Unchanged = 10.000; movement rate từ 0–100% |
| Existing nodes | Vị trí hash cũ không thay đổi |
| New ownership | Keys đổi owner chỉ chuyển đến node-d nếu không có collision |
| Movement count | Moved keys bằng key count của node-d trong điều kiện trên |
| Reproducibility | Chạy lại cho cùng kết quả |
| Visualization | Số liệu khớp CSV |

Nếu có hash-position collision hoặc bất thường, ghi nhận và giải thích, không che giấu hay sửa số liệu thủ công.

Chạy từ `homework_2/`:

```bash
python -m pytest exercise_3/test_hash_ring.py -v
python -m exercise_3.experiment
python -m exercise_3.visualization
```

Chạy chính thức một lần, chạy lại để kiểm chứng tính tái lập và so sánh các CSV. Hai lần chạy không phải hai mẫu thống kê độc lập vì dữ liệu và thuật toán được giữ cố định.

#### Phương pháp phân tích kết quả

Bảng tổng hợp:

| Virtual nodes | Moved keys | Movement (%) | Imbalance Before | Imbalance After |
| ---: | ---: | ---: | ---: | ---: |
| 1 |  |  |  |  |
| 8 |  |  |  |  |
| 64 |  |  |  |  |

**Key Movement:** So sánh tỷ lệ keys di chuyển giữa ba cấu hình và mức tham chiếu 25%; giải thích ảnh hưởng của vị trí hash đến lượng keys node mới tiếp quản.

**Load Distribution:** Dùng Stacked Bar 100% và Imbalance Ratio đánh giá mức cân bằng trước và sau scale-out. Xác định cấu hình phân phối keys đồng đều hơn từ kết quả thực tế.

**Trade-offs:** Phân tích lợi ích của virtual nodes so với chi phí quản lý thêm vị trí hash và metadata. Nêu giới hạn của số lượng keys khi đại diện workload (ví dụ, không phải mọi key đều nhận cùng lưu lượng request).

Không mặc định rằng nhiều virtual nodes luôn làm giảm movement rate hoặc imbalance. Không kết luận cải thiện throughput hoặc latency nếu không đo các chỉ số đó.

#### Nội dung report.md

```markdown
# Exercise 3 — Consistent Hashing
Thành viên:

## Phương pháp thực nghiệm
## Kết quả thực nghiệm
## Biểu đồ
## Phân tích kết quả và trade-offs
## Kết luận và tài liệu tham khảo
```

Trình bày bộ dữ liệu, cấu hình, công thức, bảng kết quả, hai biểu đồ thật và phần phân tích movement, distribution, imbalance.

Tham khảo cách đính kèm kết quả trong report.md:

```markdown
- [Hashing results](./hashing_results.csv)
- [Distribution results](./distribution_results.csv)

![Key Movement Rate](./key_movement.png)
![Load Distribution Before and After](./load_distribution.png)
```

#### Checklist nghiệm thu

- [ ] HashRing bám sát Listing 2.1.
- [ ] Đúng 10.000 Vehicle IDs cố định; giữ nguyên các biến kiểm soát.
- [ ] Scale-out từ 3 lên 4 node với 1, 8, 64 virtual nodes.
- [ ] Tính đúng movement rate, distribution và Imbalance Ratio.
- [ ] CSV có đúng 3 và 21 dòng dữ liệu.
- [ ] Hai biểu đồ sinh trực tiếp từ CSV, có nhãn và đơn vị.
- [ ] Unit test và validation kiểm tra thuật toán, tổng keys và key movement.
- [ ] Chạy lại cho kết quả nhất quán.
- [ ] report.md phân tích kết quả, trade-off và giới hạn.

---

---

### Exercise 4 — Raft Reading

#### Yêu cầu đề bài

Đọc Raft Paper và giải thích hai invariant giúp đảm bảo leader mới không làm mất những log entries đã được commit.

Hai invariant nhóm lựa chọn: Log Matching và Leader Completeness. Bổ sung một sơ đồ Leader Failover. Không yêu cầu lập trình Raft hoặc xây dựng simulator.

#### Tài liệu cần đọc

Diego Ongaro và John Ousterhout (2014), *In Search of an Understandable Consensus Algorithm*, USENIX ATC 2014. [Raft Paper](https://raft.github.io/raft.pdf).

| Section | Nội dung |
| --- | --- |
| 5.1 | Raft Basics |
| 5.2 | Leader Election |
| 5.3 | Log Replication |
| 5.4 | Safety |
| 5.4.1 | Election Restriction |
| 5.4.2 | Committing Entries from Previous Terms |
| 5.4.3 | Safety Argument |

Đọc trực tiếp paper, đối chiếu mục và trang theo phiên bản sử dụng trước khi trích dẫn. Không cần nghiên cứu sâu log compaction hoặc membership changes nếu không phục vụ lập luận.

#### Kiến thức cần nắm

Raft là thuật toán đồng thuận giúp các node duy trì replicated log nhất quán. Khi leader gặp lỗi, một leader mới được bầu nếu hệ thống vẫn đáp ứng điều kiện bầu cử.

| Khái niệm | Ý nghĩa |
| --- | --- |
| Leader | Điều phối log replication |
| Follower | Tiếp nhận log từ leader |
| Candidate | Node tham gia election |
| Term | Nhiệm kỳ |
| Log Index | Vị trí entry trong log |
| Replicated Entry | Entry đã được sao chép |
| Committed Entry | Entry đã đáp ứng điều kiện commit |
| Majority | Đa số node |
| Invariant | Tính chất luôn được duy trì |

$$\text{Majority}=\left\lfloor\frac{N}{2}\right\rfloor+1$$

Cụm ba node cần hai node để hình thành majority.

```mermaid
flowchart TD
    A["Node A — Leader"] -->|"AppendEntries"| B["Node B — Follower"]
    A -->|"AppendEntries"| C["Node C — Follower"]
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class A primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class B,C process
```

*Minh họa log replication, không phải sơ đồ leader failover hoàn chỉnh.*

#### Cấu trúc và nhiệm vụ từng file

```text
exercise_4/
├── README.md
├── report.md
├── leader_failover.drawio
└── leader_failover.svg
```

| File | Nhiệm vụ |
| --- | --- |
| `leader_failover.drawio` | Sơ đồ nguồn minh họa trạng thái log trước và sau leader failure |
| `leader_failover.svg` | Bản xuất vector dùng trong báo cáo |
| `README.md` | Giới thiệu tài liệu và cách mở sơ đồ |
| `report.md` | Giải thích hai invariant, lập luận safety, phân tích và trích dẫn paper |

#### Hướng dẫn thực hiện

##### Bước 1. Nghiên cứu Log Matching

Log Matching liên quan đến tính nhất quán giữa entries có cùng index và term, cũng như log prefix trước chúng. Tự đọc định nghĩa trong paper và giải thích cả quan hệ giữa command tại entry tương ứng lẫn các entries đứng trước.

Tập trung nghiên cứu AppendEntries:

| Thành phần | Nội dung cần hiểu |
| --- | --- |
| prevLogIndex | Index của entry đứng trước entries được gửi |
| prevLogTerm | Term của entry đứng trước |
| Consistency check | Kiểm tra sự tương thích giữa leader log và follower log |
| Conflicting entries | Cách xử lý entries xung đột |

Giải thích định nghĩa, cơ chế duy trì và vai trò của invariant đối với replicated log consistency. Không chỉ dịch định nghĩa.

##### Bước 2. Nghiên cứu Leader Completeness

Leader Completeness liên quan đến việc các committed entries phải xuất hiện trong log của những leader ở các term sau.

| Cơ chế | Vai trò cần phân tích |
| --- | --- |
| Majority voting | Mối quan hệ giữa nhóm replica và nhóm cấp phiếu |
| Election restriction | Điều kiện về log của candidate |
| Commit rule | Điều kiện xác định entry đã committed |

Giải thích vì sao các cơ chế phối hợp để bảo vệ committed entries. Cần đọc safety argument trong paper thay vì chỉ giải thích majority.

##### Bước 3. Phân tích Election Restriction

Một voter không thể cấp phiếu cho candidate có log kém cập nhật hơn log của mình. Việc đủ cập nhật là một điều kiện cấp phiếu, không tự nó bảo đảm candidate thắng election.

| Tham số | Ý nghĩa |
| --- | --- |
| lastLogTerm | Term của entry cuối cùng |
| lastLogIndex | Index của entry cuối cùng |

Raft so sánh term của entry cuối trước. Nếu term bằng nhau mới so sánh index.

Hoàn thiện bảng minh họa sau, giải thích dựa trên paper:

| Candidate log | Voter log | Candidate đủ cập nhật? |
| --- | --- | --- |
| Term cao hơn, index thấp hơn | Term thấp hơn, index cao hơn |  |
| Cùng term, index cao hơn | Cùng term, index thấp hơn |  |
| Term thấp hơn, index cao hơn | Term cao hơn, index thấp hơn |  |

##### Bước 4. Phân tích Commit Rule

Phân biệt replicated entry và committed entry.

Nghiên cứu Section 5.4.2: leader không thể trực tiếp commit một entry từ term trước chỉ bằng cách đếm số replica đang lưu entry đó. Tìm hiểu điều kiện commit entry thuộc current term qua majority replication và cách các entries trước đó được commit gián tiếp.

Đây là nội dung quan trọng cho lập luận safety. Majority intersection đơn thuần chưa đủ để chứng minh Leader Completeness.

##### Bước 5. Xây dựng sơ đồ Leader Failover

File: `leader_failover.drawio`. Sử dụng cụm ba node A, B, C và ba giai đoạn:

| Giai đoạn | Nội dung cần thể hiện |
| --- | --- |
| Before Failure | Leader, follower, term, log entries, replication và commit status |
| Leader Failure | Leader gặp lỗi, trạng thái log của các node còn lại |
| After Election | Candidate, voting hợp lệ, leader mới và committed entries |

Gợi ý biểu diễn log bằng các ô có index, term và command.

```mermaid
flowchart TD
    subgraph S1["Stage 1 — Before Failure"]
      direction LR
      A1["Node A: Leader / Term ? — Log: E1 | E2 | ..."]
      B1["Node B: Follower / Term ? — Log: ?"]
      C1["Node C: Follower / Term ? — Log: ?"]
      A1 --- B1 --- C1
    end
    S1 --> S2
    subgraph S2["Stage 2 — Leader Failure"]
      direction LR
      A2["Node A: Failed"]
      B2["Node B: Role / Term ? — Log: ?"]
      C2["Node C: Role / Term ? — Log: ?"]
      A2 --- B2 --- C2
    end
    S2 --> S3
    subgraph S3["Stage 3 — After Election"]
      direction LR
      A3["Node A: Failed"]
      B3["Node B: Role / Term ? — Log: ?"]
      C3["Node C: Role / Term ? — Log: ?"]
      A3 --- B3 --- C3
    end
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class A1 primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class B1,C1 process
    classDef output fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:1.2px
    class B2,C2,B3,C3 output
    classDef failed fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d,stroke-width:1.3px
    class A2,A3 failed
```

*Khung bố cục để thành viên tự xác định term, log index, commit status, votes và leader mới. Các dấu ? không phải kết quả election.*

| Thành phần | Yêu cầu |
| --- | --- |
| Node role | Leader, Follower hoặc Candidate |
| Term | Nhiệm kỳ tương ứng |
| Log entries | Có index, term và command |
| Commit status | Phân biệt replicated và committed |
| Failure | Leader gặp lỗi |
| Election | Candidate và votes |
| Final state | Committed entries được bảo toàn |

Không xây dựng election trái với quy tắc Raft, không đánh dấu entry committed nếu chưa đáp ứng commit rule.

##### Bước 6. Xây dựng lập luận Safety

```mermaid
flowchart TD
    L["Log Matching"] --> C["Commit Rule"]
    C --> M["Majority Intersection"]
    M --> E["Election Restriction"]
    E --> F["Leader Completeness"]
    classDef primary fill:#e8effb,stroke:#2563eb,color:#172554,stroke-width:1.3px
    class L,F primary
    classDef process fill:#e3f2ef,stroke:#0f766e,color:#134e4a,stroke-width:1.3px
    class C,M,E process
```

Trình tự trên là gợi ý đọc và phát triển lập luận, không phải chuỗi suy diễn đủ để chứng minh invariant. Cần giải thích mối quan hệ giữa các quy tắc dựa vào Section 5.4.3 của paper, thay vì trình bày định nghĩa rời rạc.

Sơ đồ Leader Failover chỉ minh họa một trường hợp cụ thể. Lập luận tổng quát phải đối chiếu safety argument trong paper.

##### Bước 7. Xuất và chia sẻ sơ đồ

Xuất `leader_failover.svg` từ file nguồn Draw.io. Thực hiện cách chia sẻ nêu tại Exercise 2: cung cấp link mở đúng sơ đồ, cấp và kiểm tra quyền chỉnh sửa cho trưởng nhóm.

#### Phân tích Trade-offs

Phân tích safety và availability khi không còn majority, chi phí coordination của replication và voting, ảnh hưởng của leader failure đến khả năng phục vụ và giới hạn của failure model. Nếu không đủ majority, hệ thống không thể tiến hành bầu cử hoặc commit mới theo cơ chế thông thường; safety vẫn phải được duy trì.

Raft xét lỗi không Byzantine. Không khẳng định Raft chịu được các node cố tình gửi thông tin sai lệch.

#### Nội dung report.md

```markdown
# Exercise 4 — Raft Reading
Thành viên:

## Log Matching
## Leader Completeness

## Leader Failover
- Draw.io: [Link chỉnh sửa](URL_THUC_TE)
- Source: [leader_failover.drawio](./leader_failover.drawio)

![Leader Failover](./leader_failover.svg)

## Lập luận safety và trade-offs
## Kết luận và tài liệu tham khảo
```

Thay URL_THUC_TE bằng link chia sẻ thực tế; các lập luận quan trọng phải dẫn section hoặc trang tương ứng trong paper.

#### Checklist nghiệm thu

- [ ] Đã đọc và trích dẫn Raft Paper; giải thích đúng Log Matching và Leader Completeness.
- [ ] Phân tích election restriction và commit rule theo term.
- [ ] Phân biệt replicated và committed entries.
- [ ] Lập luận safety không chỉ dựa vào majority intersection.
- [ ] Sơ đồ Leader Failover hợp lệ, có term, index, commit status và election.
- [ ] File .drawio mở được, SVG hiển thị đúng và link có quyền chỉnh sửa.
- [ ] report.md phân tích trade-off, failure model và trả lời yêu cầu đề bài.

---

## Quy chuẩn sản phẩm và bàn giao

### Quy chuẩn trình bày

Áp dụng Academic Minimalism cho bảng, biểu đồ và sơ đồ.

| Thành phần | Quy định |
| --- | --- |
| Font | Arial hoặc DejaVu Sans |
| Nhãn kỹ thuật | Tiếng Anh |
| Caption và phân tích | Tiếng Việt |
| Số lượng | Số nguyên |
| Phần trăm | Hai chữ số thập phân khi trình bày |
| Imbalance Ratio | Hai chữ số thập phân khi trình bày |
| Biểu đồ | PNG 300 DPI |
| Sơ đồ | Draw.io và SVG |
| Màu sắc | Nhất quán, có ý nghĩa |

Không dùng biểu đồ 3D, gradient, hình trang trí hoặc hiệu ứng không phục vụ phân tích.

Nội dung `.gitignore` phù hợp cho Homework 2 (đối chiếu trước với cấu hình hiện có):

```gitignore
__pycache__/
*.py[cod]
.venv/
venv/
.pytest_cache/
.coverage
htmlcov/
.DS_Store
Thumbs.db
*.tmp
*.bak
*.log
.env
```

Không ignore CSV, PNG, SVG và Draw.io vì đây là sản phẩm bàn giao. Không tạo các file như AI_NOTES.md, SUMMARY.md hoặc FINAL_SUMMARY.md nếu không có lý do sử dụng thực tế.

### Quy định viết report.md

report.md là tài liệu bàn giao nội dung, **không phải một bài báo cáo học thuật riêng**.

Trưởng nhóm cần hiểu thành viên đã làm gì, bằng phương pháp nào, kết quả ra sao, phân tích được gì và câu trả lời cho đề bài là gì. Sử dụng khung riêng trong mỗi Exercise và đính kèm file liên quan bằng đường dẫn tương đối.

- Không cần trang bìa, mục lục, lời mở đầu dài.
- Không sao chép toàn bộ lý thuyết từ README chung.
- Không giới hạn cứng số trang; viết súc tích và đầy đủ.
- Chỉ dẫn số liệu, kết quả kiểm thử và tài liệu thực tế; phân biệt giá trị lý thuyết với kết quả chạy chương trình.
- Exercise 2 và 4 bắt buộc cung cấp link Draw.io mở đúng sơ đồ và có quyền chỉnh sửa cho trưởng nhóm, kèm file nguồn và SVG.

### Sản phẩm cần bàn giao

| Sản phẩm | Ex. 1 | Ex. 2 | Ex. 3 | Ex. 4 |
| --- | ---: | ---: | ---: | ---: |
| Python source files | 3 | 0 | 4 | 0 |
| CSV | 1 | 0 | 2 | 0 |
| Biểu đồ PNG | 0 | 0 | 2 | 0 |
| Draw.io source | 0 | 2 | 0 | 1 |
| SVG | 0 | 2 | 0 | 1 |
| Link chỉnh sửa Draw.io | 0 | 2 | 0 | 1 |
| README | 1 | 1 | 1 | 1 |
| report.md | 1 | 1 | 1 | 1 |

Trưởng nhóm nghiệm thu từng Exercise dựa trên checklist tương ứng, kiểm tra kết quả, tài liệu, link, phạm vi thay đổi và mức độ hiểu bài trước khi merge PR vào main.

Báo cáo PDF tối đa 4 trang được trưởng nhóm tổng hợp sau khi cả bốn bài hoàn thành; chưa thuộc giai đoạn khởi tạo.

### Tài liệu tham khảo

| Tài liệu | Sử dụng |
| --- | --- |
| Lecture 03 — Distributed Systems Foundations I (L03_Failures_Time_Replication_Consensus.pdf) | Tất cả Exercise; slide 35 là đề bài, slide 16 là Listing 2.1 |
| [Raft Paper](https://raft.github.io/raft.pdf) | Exercise 4 |
| [Python Documentation](https://docs.python.org/3/) | Exercise 1, 3 |
| [Matplotlib Documentation](https://matplotlib.org/stable/) | Exercise 3 |
| [Pytest Documentation](https://docs.pytest.org/) | Kiểm thử |
| [Draw.io Documentation](https://www.drawio.com/doc/) | Vẽ và chia sẻ sơ đồ |
| [Git Documentation](https://git-scm.com/doc) | Git Workflow |

Các sơ đồ và khung biểu đồ trong README chỉ là minh họa hướng dẫn, không thay thế sản phẩm thành viên tự hoàn thành.
