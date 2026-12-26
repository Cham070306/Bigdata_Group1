# Exercise 4 — Raft Reading

**Thành viên:** Bigdata Group 1
**Phạm vi:** Phân tích `Log Matching`, `Leader Completeness` và một kịch bản `Leader Failover` trong cụm 3 node.

## 1. Log Matching

**Invariant.** Nếu hai logs chứa entries có cùng `index` và `term`, thì các entries tại vị trí đó có cùng `command`; hơn nữa, mọi entry đứng trước vị trí đó trong hai logs cũng giống nhau. Đây là invariant về prefix consistency, không chỉ là việc hai node tình cờ có cùng một entry đơn lẻ.

**Cơ chế duy trì.** Khi leader gửi `AppendEntries`, request chứa `prevLogIndex` và `prevLogTerm`. Follower chỉ chấp nhận các entries mới nếu entry tại `prevLogIndex` của follower tồn tại và có cùng `term`. Nếu consistency check thất bại, follower từ chối request; leader lùi `nextIndex` và thử lại với prefix ngắn hơn. Khi một entry xung đột (cùng index nhưng khác term), follower xoá entry xung đột cùng các entry sau nó rồi nhận suffix từ leader. Vì vậy, một suffix chưa được commit có thể bị thay thế, nhưng prefix đã khớp thì không bị thay đổi tùy tiện.

**Ý nghĩa đối với safety.** Các node không thể coi hai commands khác nhau là cùng một committed position. Khi một entry đã được xác nhận trong một prefix chung, việc replication tiếp tục sẽ mở rộng cùng prefix đó; đây là nền tảng để các committed entries được diễn giải giống nhau trên replicated state machine.

**Đối chiếu tài liệu:** Raft paper, Section 5.3, đoạn *Log Matching Property* và mô tả `AppendEntries` consistency check (USENIX ATC 2014, PDF pp. 4–5; số trang có thể thay đổi theo bản PDF).

## 2. Leader Completeness

**Invariant.** Nếu một log entry được committed trong một term, thì entry đó sẽ có mặt trong logs của tất cả các leaders ở các term lớn hơn. Nói cách khác, leader mới không được phép dẫn dắt cluster mà thiếu một entry đã committed.

Invariant này không có nghĩa mọi entry đã replicated đều chắc chắn tồn tại mãi. Một entry chỉ nằm trên một hoặc vài node nhưng chưa committed vẫn có thể bị thay thế sau election. Điểm bảo vệ ở đây là trạng thái `committed`, cùng với điều kiện election và commit của Raft.

### Vì sao election restriction bảo vệ committed entries

Trong `RequestVote`, voter chỉ cấp phiếu nếu candidate có log **at least as up-to-date** như log của voter. Raft so sánh `lastLogTerm` trước; chỉ khi hai term bằng nhau mới so sánh `lastLogIndex`.

| Candidate log so với voter | Voter log | Candidate đủ cập nhật? | Lý do |
| --- | --- | --- | --- |
| `lastLogTerm` cao hơn, index thấp hơn | term thấp hơn, index cao hơn | Có | Term cuối cao hơn được ưu tiên. |
| Cùng term, index cao hơn | Cùng term, index thấp hơn | Có | Cùng term nên index lớn hơn được ưu tiên. |
| `lastLogTerm` thấp hơn, index cao hơn | term cao hơn, index thấp hơn | Không | Term cuối thấp hơn nên log không đủ mới. |

Một candidate có log chứa committed entry sẽ thắng được đa số chỉ khi log của candidate không kém cập nhật so với các voters. Do một majority mới luôn giao với majority đã dùng để commit, election restriction ngăn candidate thiếu committed entry nhận đủ phiếu. Đây là phần cốt lõi của lập luận trong Section 5.4.3, chứ không phải chỉ là kết luận từ majority intersection.

### Vì sao commit rule cần phân biệt term

Leader có thể đánh dấu một entry của **current term** là committed sau khi entry được replicated trên majority. Khi một entry current-term đã commit, các entries trước đó trong cùng log prefix cũng được commit gián tiếp nhờ Log Matching. Ngược lại, leader không được chỉ đếm số replica đang chứa một entry của **previous term** rồi tự đánh dấu entry đó committed; Section 5.4.2 nêu rõ quy tắc này để tránh một leader cũ và leader mới cùng diễn giải sai trạng thái commit.

Do đó:

- `replicated` chỉ có nghĩa entry đã xuất hiện trên nhiều logs;
- `committed` nghĩa entry đã đáp ứng commit rule và state machine có thể áp dụng an toàn;
- election restriction bảo đảm leader mới được chọn có prefix chứa các entries đã committed;
- Log Matching bảo đảm prefix ấy có cùng nội dung và cùng command trên các replicas.

**Đối chiếu tài liệu:** Raft paper, Section 5.4 *Safety*, Section 5.4.1 *Election Restriction*, Section 5.4.2 *Committing Entries from Previous Terms* và Section 5.4.3 *Safety Argument* (USENIX ATC 2014, PDF pp. 6–8; số trang có thể thay đổi theo bản PDF).

## 3. Leader Failover

Sơ đồ dùng cụm 3 node `A`, `B`, `C`, trong đó majority là 2. Ở `Term 2`, `A` là leader và entry `y` tại index 2 đã được replicated trên `A` và `B`, nên đã committed. Sau khi `A` lỗi, `B` trở thành candidate ở `Term 3`; `C` cấp phiếu vì log của `B` mới hơn log của `C`. `B` nhận hai phiếu (`B` và `C`), trở thành leader và giữ nguyên entry `y`.

- [Source Draw.io](./leader_failover.drawio)
- [SVG sơ đồ](./leader_failover.svg)

![Leader Failover](./leader_failover.svg)

**Caption — Diễn biến leader failover:** `y` đã committed trước failure vì có trên majority `A` và `B`; sau election, `B` giữ `y`, còn `C` sẽ được sửa log qua `AppendEntries` từ leader mới. Sơ đồ không biểu diễn một entry chưa commit bị overwrite; đây là một trường hợp cụ thể dùng để minh họa safety invariant.

## 4. Lập luận safety và trade-offs

### Lập luận safety

1. `A` chỉ commit `y` sau khi `y` của current term 2 có trên majority `A`–`B`.
2. `B` nằm trong majority đó và vì vậy mang `y` khi `A` thất bại.
3. Ở term 3, `B` không thể bị voter có log mới hơn từ chối trong kịch bản này; `C` có log ngắn hơn và cấp phiếu cho `B`.
4. Nếu một candidate thiếu `y` muốn thắng, candidate đó phải nhận phiếu từ một majority. Majority này phải giao với majority đã commit `y`; voter ở giao điểm có log đủ mới sẽ không cấp phiếu cho candidate thiếu `y`.
5. Vì vậy, leader mới hợp lệ không làm mất `y`. Khi leader mới gửi `AppendEntries`, Log Matching đưa các node còn thiếu về cùng prefix.

### Trade-offs và giới hạn

- Khi còn majority, Raft có thể bầu leader mới và tiếp tục commit entries; trong cụm 3 node, một node lỗi vẫn còn khả năng phục vụ các thao tác ghi sau khi election hoàn tất.
- Khi mất từ 2 node trở lên trong cụm 3 node, không còn majority. Cluster phải dừng election thành công và không thể commit entries mới theo cơ chế thông thường. Điều này làm giảm availability nhưng bảo vệ safety.
- Replication và voting yêu cầu network coordination, message round-trip và lưu metadata như `term`, `vote`, `nextIndex`, `matchIndex`; leader failure còn gây ra thời gian election và có thể làm request đang chờ thất bại.
- Lập luận trên giả định crash failure và network failure theo mô hình Raft, không phải Byzantine failure. Raft không tự bảo vệ trước node cố tình gửi dữ liệu sai.
- `Log Matching` không ngăn mọi uncommitted entry bị thay thế. Chỉ các committed entries được safety argument bảo vệ xuyên qua các term.

## 5. Kết luận

`Log Matching` giữ cho các logs có chung index-term cùng một command và cùng prefix. `Leader Completeness` bảo đảm mọi leader ở term sau đều chứa các entries đã committed. Hai invariant kết hợp với majority-based commit và election restriction giải thích vì sao leader failover có thể thay đổi vai trò, nhưng không được làm mất dữ liệu đã commit.

## Tài liệu tham khảo

1. Diego Ongaro and John Ousterhout, *In Search of an Understandable Consensus Algorithm (Extended Version)*, USENIX ATC 2014, Sections 5.3–5.4. [Raft paper](https://raft.github.io/raft.pdf).
2. Raft official website, [https://raft.github.io/](https://raft.github.io/).
