# Exercise 3 · Consistent Hashing

[Hướng dẫn nhóm](../README.md#exercise-3--consistent-hashing) · [Báo cáo và biểu đồ](./report.md)

## Checklist nghiệm thu

- [x] Đối chiếu với Listing 2.1 trên slide 16 của Lecture 03 và kiểm tra cả hai ví dụ trước và sau khi thêm D.
- [x] Chạy từng cấu hình 1, 8 và 64 virtual nodes với cùng 10.000 mã xe khi tăng từ 3 lên 4 server.
- [x] Xác định CSV và các cột dữ liệu dùng cho từng biểu đồ trong bảng bên dưới.
- [x] Bàn giao hai biểu đồ, kết quả kiểm thử và [phân tích dựa trên số liệu](./report.md#phân-tích-kết-quả-và-trade-offs).

## Chạy trên Windows

Dùng Python 3.10 trở lên. Mở PowerShell tại thư mục gốc của repository trên nhánh `exercise_3`. Nếu đã có môi trường `.venv` ở đây, bỏ qua lệnh đầu.

```powershell
python -m venv .venv
cd homework_2
$py = "..\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
& $py -m pytest exercise_3/test_hash_ring.py -v
& $py -m exercise_3.experiment
& $py -m exercise_3.visualization
```

## Đọc kết quả theo từng bước

1. [hash_ring.py](./hash_ring.py) đặt mỗi server tại VN vị trí. Ví dụ, với VN = 8, server A có các tên từ `node-a#0` đến `node-a#7`. Mỗi mã xe thuộc server ở vị trí đầu tiên có giá trị băm lớn hơn hoặc bằng giá trị băm của mã xe. Nếu vượt điểm cuối, quay về điểm đầu.
2. [experiment.py](./experiment.py) sinh `veh-00001` đến `veh-10000`. Với mỗi VN trong 1, 8, 64, chương trình tạo vòng mới, thêm A, B, C rồi ghi nhớ chủ sở hữu từng mã. Sau khi thêm D, chương trình tra lại cùng tập mã và đếm các mã đổi server. Chỉ hai bảng tổng hợp được lưu.
3. [visualization.py](./visualization.py) đọc hai bảng bên dưới. Sau khi thay đổi thí nghiệm, cần chạy lại cả lệnh tạo CSV và lệnh vẽ hình.

| Dữ liệu đầu vào | Cột dùng để vẽ | Kết quả |
| --- | --- | --- |
| [Bảng tổng hợp](./hashing_results.csv) | `virtual_nodes`, `movement_rate` | [Tỷ lệ di chuyển](./key_movement.png) |
| [Phân phối theo server](./distribution_results.csv) | `stage`, `virtual_nodes`, `node`, `key_percentage` | [Phân phối tải](./load_distribution.png) |

## Kiểm chứng

Trên Python 3.12.10, cả 15 trường hợp trong [test_hash_ring.py](./test_hash_ring.py) đều đạt. Khi chạy lại trong thư mục tạm, hai CSV và hai PNG đều trùng từng byte với các tệp đã lưu.

Theo Listing 2.1, `HashRing()` mặc định dùng 32 vị trí ảo mỗi server. Thực nghiệm truyền trực tiếp 1, 8 hoặc 64. Với `HashRing(virtual_nodes=64)`, hai mã minh họa trên slide 16 cho kết quả sau.

| Mã trên slide | Trước khi thêm D | Sau khi thêm D |
| --- | --- | --- |
| `veh-001` | `node-b` | `node-d` |
| `veh-002` | `node-c` | `node-c` |

Hai mã ba chữ số chỉ dùng trong kiểm thử. Thực nghiệm dùng mã năm chữ số vì thay đổi số 0 ở đầu sẽ thay đổi chuỗi đầu vào của hàm băm.

Phần kiểm tra bổ sung từ chối số vị trí ảo không nguyên dương, vòng rỗng khi tra cứu, tên server rỗng hoặc trùng và va chạm vị trí. Chương trình kiểm tra toàn bộ vị trí mới trước khi chèn để tránh cập nhật dở dang nếu có va chạm.
