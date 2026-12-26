import csv
import itertools
from pathlib import Path

from exercise_1.quorum_calculator import analyze

OUTPUT_PATH = Path(__file__).resolve().parent / "quorum_results.csv"
REPLICA_COUNTS = (3, 5, 7)
MAX_FAILURES = 2
FIELDNAMES = [
    "n", "r", "w", "failed_nodes", "active_nodes", "overlap",
    "read_available", "write_available", "both_available",
    "max_read_failures", "max_write_failures", "max_both_failures",
]


def generate_cases() -> list[tuple[int, int, int, int]]:
    """Trả về tất cả các tổ hợp (N, R, W, F) trong miền thử nghiệm."""
    return [
        (n, r, w, f)
        for n in REPLICA_COUNTS
        for r, w, f in itertools.product(
            range(1, n + 1), range(1, n + 1), range(MAX_FAILURES + 1)
        )
    ]


def run_experiment() -> list[dict[str, object]]:
    """Phân tích từng trường hợp và trả về các hàng theo đúng thứ tự sinh."""
    return [analyze(n, r, w, f) for n, r, w, f in generate_cases()]


def write_csv(rows: list[dict[str, object]], path: Path = OUTPUT_PATH) -> None:
    """Ghi các hàng phân tích vào tệp CSV."""
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    """Chạy experiment và ghi kết quả vào tệp CSV."""
    rows = run_experiment()
    write_csv(rows)
    print(f"Wrote {len(rows)} cases to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()