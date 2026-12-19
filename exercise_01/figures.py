"""Render self-contained SVG charts from the two measured outputs."""
import csv
import json
from pathlib import Path
from html import escape

base = Path(__file__).resolve().parents[1] / "report/exercise_01"
folder = base / "figures"
folder.mkdir(exist_ok=True)
data = json.loads((base / "output.txt").read_text(encoding="utf8"))


def chart(name, title, axis, pairs, digits=0):
    items = list(pairs)
    height = 110 + len(items)*30
    maximum = max(v for _, v in items) or 1
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" '
             'font-family="Arial,sans-serif" fill="#14324a">',
             '<rect width="100%" height="100%" fill="#f7fafc"/>',
             f'<text x="24" y="35" font-size="24" font-weight="bold">{title}</text>',
             f'<text x="24" y="64">{axis}</text>']
    for i, (label, value) in enumerate(items):
        y = 84+i*30
        w = 510*value/maximum
        color = "#b45309" if value == maximum else "#087976"
        lines.extend([f'<text x="232" y="{y+15}" text-anchor="end">{escape(label)}</text>',
                      f'<rect x="245" y="{y}" width="{w}" height="18" fill="{color}"/>',
                      f'<text x="{255+w}" y="{y+15}">{value:.{digits}f}</text>'])
    (folder/f"{name}.svg").write_text("\n".join(lines+["</svg>"]), encoding="utf8")


chart("volume", "Dung lượng Parquet nếu quy mô tháng giữ nguyên", "Số tháng • MB (10⁶ byte)",
      [(f"{i} tháng", i*data["MB"]) for i in (1, 6, 12, 24, 60)], 2)
chart("days", "Lượt đón từng ngày", "Ngày địa phương • lượt đón", data["days"].items())
chart("hours", "Lượt đón cộng dồn tháng 01/2025", "Giờ bắt đầu tại New York • lượt đón",
      data["hours"].items())
chart("zones", "10 vùng đón khách nhiều nhất tháng 01/2025", "PULocationID • lượt đón",
      data["PULocationID"].items())
for key, title in [("missing", "Ô trống theo cột"), ("issues", "Các nhóm cần kiểm tra")]:
    chart(key, title, "Cột hoặc mã kiểm tra • % tổng số dòng trong tệp",
          [(k, v["pct"]) for k,v in data[key].items()], 5)
with (base/"benchmark_results.csv").open(encoding="utf8") as src:
    pairs = [(r["query"]+" / "+label, float(r[k])) for r in csv.DictReader(src) if r["sla_s"]
             for k,label in [("first","lần đầu"), ("median","trung vị sau"), ("sla_s","SLA")]]
chart("sla", "Độ trễ truy vấn và ngưỡng đề xuất", "Truy vấn / chỉ tiêu • giây", pairs, 4)
