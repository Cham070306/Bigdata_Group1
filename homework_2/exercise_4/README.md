# Exercise 4 · Raft Reading

[Homework 2](../README.md) · Nhánh `exercise_4` · Thư mục `homework_2/exercise_4/`

## Yêu cầu đề bài (tóm tắt)

Đọc bài báo gốc về Raft, giải thích hai bất biến an toàn và vẽ sơ đồ leader failover.

## Mục tiêu

Liên hệ lập luận về an toàn trong bài báo với diễn biến khi cụm mất leader.

## Phạm vi

Bám sát hai bất biến theo Task Specification 04 và trình bày một kịch bản leader failover.

## Yêu cầu kỹ thuật

Giữ thuật ngữ kỹ thuật bằng tiếng Anh. Dẫn mục hoặc trang của bài báo cho từng bất biến. Sơ đồ cần phân biệt các nút, vai trò và thứ tự sự kiện.

## Sản phẩm cần nộp

Phần giải thích hai bất biến bằng lời của thành viên, sơ đồ leader failover và chú thích kèm nguồn.

## Checklist nghiệm thu

- [ ] Mỗi bất biến có tên, lời giải thích và vị trí đối chiếu trong bài báo.
- [ ] Sơ đồ thể hiện diễn biến từ khi leader gặp lỗi đến khi có leader mới.
- [ ] Thuật ngữ và thứ tự sự kiện nhất quán giữa sơ đồ và phần giải thích.

## Phần thành viên tự hoàn thành

### Safety invariant 1

Nêu tên, giải thích và dẫn mục liên quan.

### Safety invariant 2

Nêu tên, giải thích và dẫn mục liên quan.

### Leader failover

Chèn sơ đồ và diễn giải các mốc thời gian theo bài báo.

## Tài liệu bắt buộc

- Đề gốc Homework 2, Exercise 4.
- Task Specification 04 — Raft Reading.
- Diego Ongaro và John Ousterhout, *In Search of an Understandable Consensus Algorithm*, USENIX ATC 2014.
