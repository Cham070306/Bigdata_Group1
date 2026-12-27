# Exercise 1 — Quorum Calculator

Thành viên: **Trần Trường Thịnh**

## Cách thực hiện

### Công thức

N là số replica, R và W là số replica tối thiểu phải phản hồi khi đọc và ghi, F là số node lỗi, A = N − F là số node còn hoạt động. Đầu vào hợp lệ là các số nguyên thỏa N > 0, 1 ≤ R, W ≤ N và 0 ≤ F ≤ N.

| Đại lượng | Công thức |
|---|---|
| Overlap giữa tập đọc và tập ghi | R + W > N |
| Đọc được | A ≥ R |
| Ghi được | A ≥ W |
| Đọc và ghi được | A ≥ max(R, W) |
| Số node lỗi tối đa vẫn đọc được | N − R |
| Số node lỗi tối đa vẫn ghi được | N − W |
| Số node lỗi tối đa vẫn đọc và ghi được | N − max(R, W) |

### Cách chạy

Các lệnh được chạy tại thư mục `homework_2`. Chạy calculator cho một cấu hình:

```powershell
python -m exercise_1.quorum_calculator --n 5 --r 3 --w 3 --failed-nodes 1
```

Chạy thí nghiệm để sinh file kết quả:

```powershell
python -m exercise_1.experiment
```

Thí nghiệm xét N ∈ {3, 5, 7}, mọi R và W từ 1 đến N, F ∈ {0, 1, 2}, tổng cộng 249 trường hợp. Kết quả đầy đủ: [quorum_results.csv](./exercise_1/quorum_results.csv)

### Cách kiểm thử

Chạy unit test:

```powershell
python -m pytest exercise_1/test_quorum.py -v
```

Kiểm tra khả năng tái lập bằng cách sao lưu kết quả, chạy lại thí nghiệm rồi so sánh hai file:

```powershell
Copy-Item exercise_1\quorum_results.csv exercise_1\run1.csv
python -m exercise_1.experiment
Compare-Object (Get-Content exercise_1\run1.csv) (Get-Content exercise_1\quorum_results.csv)
Remove-Item exercise_1\run1.csv
```

## Kết quả thực nghiệm

Bốn nhóm cấu hình đại diện gồm Read-optimized (R = 1, W = N), Write-optimized (R = N, W = 1), Balanced (R = W = (N + 1)/2) và Non-overlapping (R = W = (N − 1)/2).

| Nhóm | N | R | W | Overlap | F=0 | F=1 | F=2 |
|---|---|---|---|---|---|---|---|
| Read-optimized | 3 | 1 | 3 | Có | RW | R | R |
| Write-optimized | 3 | 3 | 1 | Có | RW | W | W |
| Balanced | 3 | 2 | 2 | Có | RW | RW | — |
| Non-overlapping | 3 | 1 | 1 | Không | RW | RW | RW |
| Read-optimized | 5 | 1 | 5 | Có | RW | R | R |
| Write-optimized | 5 | 5 | 1 | Có | RW | W | W |
| Balanced | 5 | 3 | 3 | Có | RW | RW | RW |
| Non-overlapping | 5 | 2 | 2 | Không | RW | RW | RW |
| Read-optimized | 7 | 1 | 7 | Có | RW | R | R |
| Write-optimized | 7 | 7 | 1 | Có | RW | W | W |
| Balanced | 7 | 4 | 4 | Có | RW | RW | RW |
| Non-overlapping | 7 | 3 | 3 | Không | RW | RW | RW |

RW: đọc và ghi được; R: chỉ đọc; W: chỉ ghi; —: không đọc và không ghi được.

Kết quả pytest: 26/26 test passed trong 0,08 s (Python 3.15.1, pytest 9.2.0).

| Nội dung kiểm thử | Số test |
|---|---|
| Từ chối đầu vào không hợp lệ | 11 |
| Điều kiện overlap | 3 |
| Khả năng đọc, ghi khi có node lỗi | 6 |
| Số node lỗi tối đa (fault tolerance) | 3 |
| Đối chiếu tính tay với N = 5, R = 2, W = 2, F = 0 | 1 |
| Thí nghiệm có đủ 249 trường hợp duy nhất | 1 |
| Các dòng kết quả thí nghiệm khớp quy tắc | 1 |

Kết quả tái lập: lần chạy lại ghi đủ 249 trường hợp và Compare-Object không phát hiện dòng nào khác biệt so với lần chạy trước.

## Phân tích kết quả và trade-offs

### Ảnh hưởng của số node lỗi F và số replica N

F tăng làm số node hoạt động A giảm; một thao tác ngừng phục vụ khi A nhỏ hơn quorum của nó. Với Balanced, N = 3 mất cả đọc và ghi tại F = 2 (A = 1 < 2), trong khi N = 5 và N = 7 vẫn đạt RW.

Tăng N giúp Balanced chịu được nhiều node lỗi hơn (lần lượt 1, 2, 3 node), nhưng quorum cũng tăng (2, 3, 4). Tăng N không cải thiện thao tác có quorum bằng N: chỉ một node lỗi là Read-optimized mất khả năng ghi và Write-optimized mất khả năng đọc.

### Đánh đổi giữa read quorum và write quorum

Read-optimized chỉ cần một replica để đọc và vẫn đọc được khi N − 1 node lỗi, nhưng mọi replica phải hoạt động thì mới ghi được. Write-optimized đảo ngược đánh đổi này: ghi chịu lỗi tốt, đọc cần đủ N replica. Cả hai đều giữ được overlap vì R + W = N + 1.

### Balanced quorum

- Ưu điểm: có overlap và vẫn đọc, ghi được khi tối đa (N − 1)/2 node lỗi. Với N lẻ, đây là mức chịu lỗi cho cả đọc và ghi cao nhất trong các cấu hình có overlap.
- Nhược điểm: cả đọc lẫn ghi đều cần đa số replica phản hồi; khi đa số node lỗi thì mất cả hai thao tác.

### Rủi ro khi không đảm bảo overlap

Non-overlapping đạt RW ở mọi mức F đã thử và chịu được tối đa (N + 1)/2 node lỗi, nhiều hơn Balanced một node. Đổi lại, R + W = N − 1 nên tập đọc có thể không chứa replica nào vừa được ghi. Ví dụ với N = 5, R = W = 2: ghi thành công trên node 1 và 2, sau đó đọc từ node 3 và 4 sẽ nhận giá trị cũ. Vì vậy, “RW” chỉ cho biết đủ số node để phục vụ, không cho biết dữ liệu đọc được là mới nhất.

### Giới hạn của mô hình

- Availability chỉ được tính theo số node còn hoạt động; chưa mô phỏng network partition, node phản hồi chậm hay quá trình phục hồi.
- Overlap chỉ bảo đảm tập đọc và tập ghi có ít nhất một replica chung. Để trả về đúng giá trị mới nhất còn cần quản lý phiên bản, xử lý ghi đồng thời và ghi thất bại một phần. Chẳng hạn, với W = 1, hai lần ghi có thể nằm trên hai node khác nhau và xung đột.
- Thí nghiệm chỉ xét N ∈ {3, 5, 7}, F ≤ 2 và không đo latency hay throughput.

## Kết luận

Calculator xác định được overlap, khả năng đọc, ghi và mức chịu lỗi của từng cấu hình; 26 test đều đạt và thí nghiệm sinh đủ 249 trường hợp. Kết quả cho thấy quorum càng nhỏ thì thao tác tương ứng càng chịu được nhiều node lỗi, còn điều kiện R + W > N buộc phải đánh đổi giữa read quorum và write quorum. Balanced quorum là lựa chọn phù hợp khi cần overlap và coi trọng đọc, ghi như nhau. Cấu hình không overlap có availability cao hơn nhưng có thể trả về dữ liệu cũ.

## Tài liệu tham khảo

1. D. K. Gifford, “Weighted Voting for Replicated Data,” *Proc. 7th ACM SOSP*, 1979, pp. 150–162.
2. G. DeCandia et al., “Dynamo: Amazon’s Highly Available Key-value Store,” *Proc. 21st ACM SOSP*, 2007, pp. 205–220.
3. M. Kleppmann, *Designing Data-Intensive Applications*, O’Reilly Media, 2017, ch. 5: Replication.
