# Exercise 03 — Kết quả QA và minh chứng

**Revision** `6ce8da4fb0ff3dbd9a26945dd3c76b45a7eacc2a` trên GitHub main. **Kết luận** CHANGES REQUIRED. Kết quả chi tiết theo mỗi test case tại [TEST_CASES.md](TEST_CASES.md).

| PASS | FAIL | BLOCKED | NOT RUN | Tổng |
|---:|---:|---:|---:|---:|
| 9 | 13 | 1 | 2 | 25 |

- **PASS** T01, T02, T03, T04, T07, T11, T13, T16, T20.
- **FAIL** T05, T06, T08, T09, T10, T12, T14, T15, T17, T18, T19, T24, T25. Mỗi test đánh giá một tiêu chí. Các lỗi cùng nguyên nhân được gom trong báo cáo để giao việc.
- **BLOCKED** T21. Thiếu báo cáo tác giả để đối chiếu với sơ đồ.
- **NOT RUN** T22–T23. Benchmark và fault injection thuộc giai đoạn có hệ thống triển khai. QA đã làm phép tính và walkthrough thiết kế.

## Evidence register

| ID | Thao tác thực hiện | Kết quả |
|---|---|---|
| EV-01 | `git ls-remote`, `git ls-tree`, `git show` cho main; đọc PDF slide 16–29, 48–51, 53, README tổng, Exercise 03, report và HOMEWORK_GUIDE | GitHub main ở hash nêu trên; thư mục report Exercise 03 chỉ chứa `.gitkeep`. Slide 53 yêu cầu thiết kế cho ba chỉ tiêu, giải thích từng tầng và các lỗi có thể xảy ra. |
| EV-02 | Parse XML bằng ElementTree. Kiểm ID duy nhất, parent, source/target, geometry và lane. | Blob `cb51aa9575312ae4ddef7c3138a124c727016eb6`, 1 trang v2, 51 cells, 32 vertices, 17 edges, 2 root. Không lỗi XML/references, cả 17 edges có hình học tương đối. |
| EV-03 | Chrome → app.diagrams.net → File → Open from → Device → mở file; đọc canvas ở mức hiển thị 46%, chọn Flink để kiểm quyền chỉnh sửa. | Sơ đồ render đủ sáu cột, ba đường màu. Node Flink truy cập được bảng Style/Text/Arrange và Edit Text. Không gõ, lưu hoặc sửa nội dung file. |
| EV-04 | Dò ba chuỗi ID trong XML và đối chiếu mũi tên trên canvas. | Cả ba chuỗi bên dưới liên tục. Cạnh dashboard ghi aggregate một phút. Cạnh lịch sử chỉ ghi Parquet. |
| EV-05 | Tính lại bằng số thập phân theo `note_assume` và so cạnh ghi Hot/Lakehouse. | 2,16 TB/ngày, 45,36 TB tại Kafka RF 3 cho 7 ngày, raw-equivalent 64,80 TB/30 ngày, 1.576,80 TB/730 ngày. Chi tiết giới hạn và kịch bản nằm trong [CAPACITY_CALCULATION.md](CAPACITY_CALCULATION.md). |
| EV-06 | Cộng budget và trace threshold/window, alert topic, service, kênh gửi. | 4,5 s dự toán; chưa có t₀/t₁, định nghĩa normal/degraded load hoặc p99 thực đo. |
| EV-07 | Walkthrough theo `note_fail` và các node có buffer, retry, state, storage. | Có hướng khôi phục cơ bản. Hành vi khi outage dài, ACK, DLQ replay, sink unavailable và cảnh báo trễ phải làm rõ. [Failure matrix](QA_REPORT.md#phân-tích-sự-cố-theo-thiết-kế) |
| EV-08 | Đọc annotation `ing_mqtt`, `obs_box` và xem chặng nào có kiểm soát ghi rõ. | MQTT/TLS, mTLS, RBAC, mã hóa, consumer lag và alert drop rate có mặt ở mức thiết kế. |
| EV-09 | Đối chiếu phạm vi README và slide 53. | Không có benchmark throughput/latency hoặc thử lỗi runtime. Bài nộp yêu cầu thiết kế và giải thích. |

### Đường dữ liệu kiểm được trong XML

```text
src_iot → src_edge → ing_mqtt → ing_kafka
                              → proc_flink → proc_alert → srv_alert → con_alert
                              → proc_flink → sto_hot    → srv_api   → con_dash
                              → proc_spark → sto_cold   → srv_trino → con_bi
```

## Tái hiện kiểm tra tĩnh

Chạy tại repo bằng Python 3 có sẵn. Các lệnh chỉ đọc revision cố định và dùng stdout.

```bash
git ls-remote origin refs/heads/main
git ls-tree -rl 6ce8da4 exercise_03 report/exercise_03
git show 6ce8da4:exercise_03/diagrams/exercise_03_iot_architecture.drawio | python3 -c '
import sys
import xml.etree.ElementTree as ET
diagram = ET.parse(sys.stdin).getroot()
pages = diagram.findall("diagram")
assert len(pages) == 1
cells = pages[0].findall("mxGraphModel/root/mxCell")
by_id = {cell.attrib["id"]: cell for cell in cells}
assert len(by_id) == len(cells)
vertices = [cell for cell in cells if cell.get("vertex") == "1"]
edges = [cell for cell in cells if cell.get("edge") == "1"]
assert all(cell.get("parent") in by_id for cell in cells if cell.get("parent"))
for edge in edges:
    assert all(by_id[edge.attrib[end]].get("vertex") == "1" for end in ("source", "target"))
    assert edge.find("mxGeometry").get("relative") == "1"
links = {(edge.get("source"), edge.get("target")) for edge in edges}
prefix = "src_iot src_edge ing_mqtt ing_kafka".split()
for tail in ("proc_flink proc_alert srv_alert con_alert",
             "proc_flink sto_hot srv_api con_dash",
             "proc_spark sto_cold srv_trino con_bi"):
    chain = prefix + tail.split()
    assert all(pair in links for pair in zip(chain, chain[1:]))
lanes = sum(cell.get("style", "").startswith("swimlane;") for cell in vertices)
print(len(pages), len(cells), len(vertices), len(edges), lanes)
'
```

Kết quả kỳ vọng: `1 51 32 17 6`. Để tái hiện EV-03, trên Draw.io mở file cùng hash, chọn node Flink và kiểm tra bảng chỉnh sửa. Trước khi gửi sơ đồ, giữ nguyên file gốc.
