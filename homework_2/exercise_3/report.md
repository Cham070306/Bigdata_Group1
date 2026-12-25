# Exercise 3 · Consistent Hashing

Thành viên: Hoàng

**Với 64 vị trí ảo mỗi server, bốn server nhận từ 24,61% đến 25,81% số mã xe.** Đây là cấu hình cân bằng nhất trong ba lần đo. Cấu hình 1 vị trí ảo di chuyển ít mã nhất nhưng để lại gần một nửa dữ liệu ở A.

## Phương pháp thực nghiệm

Mỗi lần đo dùng một vòng mới với 1, 8 hoặc 64 vị trí ảo (VN) trên mỗi server vật lý. Thuật toán băm tên vị trí dạng `node-a#0` và mã xe bằng SHA-256, đọc 8 byte đầu theo thứ tự big-endian. Trên vòng đã sắp xếp, `bisect_left` chọn điểm trùng hoặc kế tiếp theo chiều kim đồng hồ, quay về đầu nếu cần.

Giữ cố định 10.000 mã từ `veh-00001` đến `veh-10000`. Ghi nhận server quản lý từng mã trên ba server `node-a`, `node-b`, `node-c` (Before), rồi thêm `node-d` (After). So sánh cùng một mã ở hai thời điểm.

- **Movement Rate** = số mã đổi server vật lý / 10.000 × 100%.
- **Load Distribution** của một server = số mã server giữ / 10.000 × 100%.
- **Imbalance Ratio** = số mã lớn nhất trên một server / (10.000 / N). N tính cả server có 0 mã. Tải trung bình là 3.333,33 mã trước và 2.500 mã sau khi thêm D.

## Kết quả thực nghiệm

| VN/server | Số mã đổi server | Tỷ lệ di chuyển | Imbalance Before | Imbalance After |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 950 | 9,50% | 1,77 | 1,98 |
| 8 | 1.991 | 19,91% | 1,33 | 1,49 |
| 64 | 2.581 | 25,81% | 1,07 | 1,03 |

[Bảng tổng hợp](./hashing_results.csv) · [Số mã theo server](./distribution_results.csv) · [Cách chạy và kiểm thử](./README.md)

Cả 15 kiểm thử đều đạt, bao gồm hai ví dụ ở slide 16. Mỗi giai đoạn có đủ 10.000 mã. Vị trí cũ không đổi, không phát hiện va chạm và toàn bộ mã đổi chủ đều chuyển tới D. Hai lần chạy cho kết quả CSV giống nhau. Lần chạy lại chỉ kiểm tra tính tái lập.

## Biểu đồ

![Tỷ lệ mã xe đổi server theo số vị trí ảo](./key_movement.png)

*Hình 1. Đường 25% biểu thị phần tải lý tưởng của D khi bốn server chia đều dữ liệu. Với 64 VN, D nhận nhiều hơn mức này 81 mã.*

![Phân phối mã xe trước và sau khi thêm D](./load_distribution.png)

*Hình 2. Mỗi thanh biểu diễn 10.000 mã. So sánh hai thanh cùng số VN để thấy server nào nhường mã cho D.*

## Phân tích kết quả và trade-offs

### D nhận mã xe từ server nào?

Khi thêm D, các điểm của A, B và C giữ nguyên thứ tự trên vòng. Một mã chỉ đổi chủ nếu gặp điểm mới của D trước điểm từng quản lý mã đó. Kiểm thử từng mã xác nhận không có chuyển giao giữa A, B và C. Vì vậy, có thể lấy số mã Before trừ số mã After của từng server cũ trong [bảng phân phối](./distribution_results.csv) để tính số mã chuyển sang D.

| VN/server | A → D | B → D | C → D | Tổng số mã D nhận |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 950 | 0 | 0 | 950 |
| 8 | 1.144 | 704 | 143 | 1.991 |
| 64 | 490 | 1.089 | 1.002 | 2.581 |

Tổng mỗi hàng bằng số mã đổi server trong [bảng tổng hợp](./hashing_results.csv). Do D bắt đầu với 0 mã, tỷ lệ di chuyển cũng chính là tỷ lệ mã D giữ sau khi mở rộng.

### Vì sao di chuyển ít vẫn có thể mất cân bằng?

- **1 VN.** D chỉ tiếp quản một khoảng thuộc A. A giảm từ 5.911 xuống 4.961 mã, nhưng mức trung bình giảm từ 3.333,33 xuống 2.500 mã. Vì vậy, tỷ số mất cân bằng tăng từ 1,77 lên 1,98. D chỉ giữ 9,50% số mã trong khi A vẫn giữ 49,61%.
- **8 VN.** B có nhiều mã nhất trước khi mở rộng, nhưng D nhận nhiều mã từ A hơn từ B (1.144 so với 704). Sau khi mở rộng, B vẫn giữ 37,22% số mã. Vị trí các điểm băm quyết định D tiếp quản khoảng nào, nên server đang giữ nhiều mã nhất chưa chắc chuyển đi nhiều nhất.
- **64 VN.** D nhận nhiều mã nhất từ B, tiếp đến là C. Sau khi mở rộng, D giữ nhiều nhất (2.581 mã) và C giữ ít nhất (2.461 mã). Chênh lệch chỉ còn 120 mã, tương đương 1,20 điểm phần trăm trên tổng số mã.

### Đối chiếu với mô phỏng ở slide 17

Khi tăng từ 3 lên 4 server với 64 VN, nhóm đo được **25,81%** trên 10.000 mã. Slide 17 hiển thị **26%** trên 100.000 khóa. Chênh lệch so với số hiển thị là 0,19 điểm phần trăm. Hai kết quả trùng nhau khi làm tròn đến phần trăm nguyên. Do quy mô mẫu khác nhau và slide chỉ hiển thị số nguyên, không thể suy ra chênh lệch chính xác giữa hai phép đo.

### Cân bằng tải và chi phí quản lý

So với 8 VN, cấu hình 64 VN giảm tỷ số mất cân bằng sau mở rộng từ 1,49 xuống 1,03, đồng thời chuyển thêm 590 mã. Vòng băm phải lưu 256 điểm thay vì 32. Ngoài bộ nhớ cho các điểm và ánh xạ chủ sở hữu, mỗi lần chèn bằng `bisect.insort` có thể phải dịch các phần tử phía sau để giữ danh sách có thứ tự.

### Giới hạn khi một khóa chiếm phần lớn dữ liệu (hot key)

Tỷ số 1,03 chỉ phản ánh số mã xe trên mỗi server. Theo ví dụ ở slide 18, nếu một mã chiếm 30% dung lượng dữ liệu, riêng mã đó đã vượt mức chia đều 25% cho một server. Trong mô hình mỗi mã có một chủ sở hữu, thêm VN có thể chuyển cả mã sang server khác nhưng không chia nhỏ dữ liệu của mã. Nếu nghiệp vụ cho phép, có thể tách mã theo hậu tố (salting) rồi gộp kết quả khi truy vấn.

Đây là tình huống minh họa. Thí nghiệm chưa đo dung lượng theo mã, tần suất truy cập, số byte truyền, độ trễ hay thông lượng.

## Kết luận và tài liệu tham khảo

Với bộ mã xe và tên server đã đo, **64 VN phù hợp nhất nếu ưu tiên chia đều số mã**, còn 1 VN phù hợp nếu chỉ cần giảm số mã đổi chủ. Mức 25% là mốc tham chiếu khi bốn server chia đều tải. Khi thay đổi tên server hoặc tập mã, các khoảng trên vòng có thể chứa số mã khác nhau, nên tăng VN không đảm bảo tỷ lệ di chuyển hay mức mất cân bằng luôn giảm.

1. *Big Data and Its Applications*, Lecture 03 (`L03_Failures_Time_Replication_Consensus.pdf`). Slide 15–16 trình bày vòng băm và Listing 2.1, slide 17 so sánh tỷ lệ di chuyển, slide 18 giải thích lệch tải do hot key và slide 35 nêu đề bài.
2. *Introduction to Big Data*, Lecture 01 (`BigData_Lecture01.pdf`), slide 20 và 30–32 về khóa phân vùng và mở rộng theo chiều ngang.
3. [Homework 2, Exercise 3 của nhóm](../README.md#exercise-3--consistent-hashing). Quy ước mã xe, cấu hình thực nghiệm, chỉ số và sản phẩm bàn giao.
