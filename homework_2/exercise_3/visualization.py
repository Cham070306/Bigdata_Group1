"""Render the two report figures directly from the experiment CSVs."""

import csv
from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

OUTPUT = Path(__file__).resolve().parent
COLORS = {
    "node-a": "#1E3A5F", "node-b": "#2563EB",
    "node-c": "#0F766E", "node-d": "#B45309",
}


def read_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def movement_chart(rows: list[dict]) -> Figure:
    fig = Figure(figsize=(8, 4.4), layout="constrained")
    ax = fig.subplots()
    rates = [float(row["movement_rate"]) for row in rows]
    bars = ax.bar([row["virtual_nodes"] for row in rows], rates,
                  width=0.48, color=COLORS["node-b"])
    ax.axhline(25, color=COLORS["node-d"], ls="--", lw=1.6,
               label="Ideal reference (25%)")
    ax.bar_label(bars, labels=[f"{rate:.2f}%" for rate in rates],
                 padding=5, fontweight="bold")
    ax.set_ylim(0, max(25, *rates) * 1.3)
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#E2E8F0")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_xlabel("Virtual nodes per physical node", labelpad=9)
    ax.set_ylabel("Movement rate (%)")
    ax.set_title("Key movement rate", loc="left", fontweight="bold", pad=12)
    ax.legend(loc="upper left", frameon=False)
    return fig


def distribution_chart(rows: list[dict]) -> Figure:
    fig = Figure(figsize=(9, 4.6), layout="constrained")
    ax = fig.subplots()
    values = {(r["stage"], r["virtual_nodes"], r["node"]):
              float(r["key_percentage"]) for r in rows}
    configs = sorted({r["virtual_nodes"] for r in rows}, key=int)
    labels, positions = [], []
    for group, stage in enumerate(("Before", "After")):
        for i, vn in enumerate(configs):
            y = group * (len(configs) + 0.7) + i
            positions.append(y)
            labels.append(f"{stage}    {vn:>2} VN")
            left = 0
            for node, color in COLORS.items():
                if stage == "Before" and node == "node-d":
                    continue
                share = values[stage, vn, node]
                ax.barh(y, share, left=left, height=0.74, color=color,
                        label=node.title() if stage == "After" and i == 0 else None)
                if share >= 8:
                    ax.text(left + share / 2, y, f"{share:.2f}%", color="white",
                            ha="center", va="center", fontsize=9)
                left += share
    ax.set_yticks(positions, labels, fontfamily="DejaVu Sans Mono")
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.tick_params(length=0, pad=7)
    ax.spines[:].set_visible(False)
    ax.set_xlabel("Share of keys (%)", labelpad=7)
    ax.set_title("Load distribution", loc="left", fontweight="bold", pad=14)
    ax.legend(loc="lower right", bbox_to_anchor=(1, 1), ncol=4,
              frameon=False, handlelength=1, columnspacing=1.2)
    return fig


if __name__ == "__main__":
    movement_chart(read_rows(OUTPUT / "hashing_results.csv")).savefig(
        OUTPUT / "key_movement.png", dpi=300)
    distribution_chart(read_rows(OUTPUT / "distribution_results.csv")).savefig(
        OUTPUT / "load_distribution.png", dpi=300)
