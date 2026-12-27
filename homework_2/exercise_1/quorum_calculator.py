from __future__ import annotations

import argparse
import sys


def _is_int(value: object) -> bool:
    """Trả về True nếu value là số nguyên (loại trừ bool)."""
    return isinstance(value, int) and not isinstance(value, bool)


def validate_inputs(n: int, r: int, w: int, f: int) -> None:
    """Ném ValueError nếu đầu vào nằm ngoài miền cho phép.

    Miền: N >= 1; 1 <= R <= N; 1 <= W <= N; 0 <= F <= N.
    """
    for name, value in (("N", n), ("R", r), ("W", w), ("F", f)):
        if not _is_int(value):
            raise ValueError(f"{name} must be an integer, got {value!r}")
    if n < 1:
        raise ValueError(f"N must be a positive integer, got {n}")
    if not 1 <= r <= n:
        raise ValueError(f"R must be between 1 and N ({n}), got {r}")
    if not 1 <= w <= n:
        raise ValueError(f"W must be between 1 and N ({n}), got {w}")
    if not 0 <= f <= n:
        raise ValueError(f"F must be between 0 and N ({n}), got {f}")


def check_overlap(n: int, r: int, w: int) -> bool:
    """Trả về True nếu mọi read quorum và write quorum có ít nhất một replica chung.

    Chỉ đảm bảo giao nhau về tập hợp, không đảm bảo linearizability.
    """
    return r + w > n


def check_availability(n: int, r: int, w: int, f: int) -> dict[str, bool]:
    """Trả về khả năng đọc, ghi và cả hai khi có F node lỗi."""
    active = n - f
    return {
        "read_available": active >= r,
        "write_available": active >= w,
        "both_available": active >= max(r, w),
    }


def calculate_fault_tolerance(n: int, r: int, w: int) -> dict[str, int]:
    """Trả về số node lỗi tối đa mà từng thao tác có thể chịu được."""
    return {
        "max_read_failures": n - r,
        "max_write_failures": n - w,
        "max_both_failures": n - max(r, w),
    }


def analyze(n: int, r: int, w: int, f: int) -> dict[str, object]:
    """Kiểm tra đầu vào và trả về toàn bộ kết quả phân tích dạng dict phẳng.

    Các key trùng với tên cột CSV được dùng trong experiment.py.
    """
    validate_inputs(n, r, w, f)
    availability = check_availability(n, r, w, f)
    tolerance = calculate_fault_tolerance(n, r, w)
    return {
        "n": n,
        "r": r,
        "w": w,
        "failed_nodes": f,
        "active_nodes": n - f,
        "overlap": check_overlap(n, r, w),
        **availability,
        **tolerance,
    }


def format_report(result: dict[str, object]) -> str:
    """Định dạng kết quả phân tích thành khối văn bản QUORUM ANALYSIS."""
    def yes_no(value: object) -> str:
        return "Yes" if value else "No"

    lines = [
        "QUORUM ANALYSIS",
        f"Total replicas: {result['n']}",
        f"Active replicas: {result['active_nodes']}",
        f"Read quorum: {result['r']}",
        f"Write quorum: {result['w']}",
        f"Failed nodes: {result['failed_nodes']}",
        "",
        f"Quorum overlap: {yes_no(result['overlap'])}",
        f"Read available: {yes_no(result['read_available'])}",
        f"Write available: {yes_no(result['write_available'])}",
        f"Both available: {yes_no(result['both_available'])}",
        "",
        f"Maximum read failures: {result['max_read_failures']}",
        f"Maximum write failures: {result['max_write_failures']}",
        f"Maximum failures for both: {result['max_both_failures']}",
    ]
    return "\n".join(lines)


def prompt_int(label: str) -> int:
    """Hỏi người dùng cho đến khi nhập được một số nguyên."""
    while True:
        raw = input(f"{label}: ").strip()
        try:
            return int(raw)
        except ValueError:
            print(f"  '{raw}' không phải số nguyên. Vui lòng nhập lại.")


def run_interactive() -> dict[str, object]:
    """Thu thập N, R, W, F từ người dùng và trả về kết quả phân tích.

    Hỏi lại cho đến khi đầu vào hợp lệ.
    """
    while True:
        n = prompt_int("Number of replicas (N)")
        r = prompt_int("Read quorum (R)")
        w = prompt_int("Write quorum (W)")
        f = prompt_int("Failed nodes")
        try:
            return analyze(n, r, w, f)
        except ValueError as exc:
            print(f"Invalid input: {exc}\n")


def build_parser() -> argparse.ArgumentParser:
    """Tạo bộ phân tích tham số dòng lệnh cho chế độ truyền tham số trực tiếp."""
    parser = argparse.ArgumentParser(
        description="Phân tích overlap và availability của quorum cho một tập replica."
    )
    parser.add_argument("--n", type=int, help="Số replica (N)")
    parser.add_argument("--r", type=int, help="Read quorum (R)")
    parser.add_argument("--w", type=int, help="Write quorum (W)")
    parser.add_argument(
        "--failed-nodes", type=int, default=0, help="Số node lỗi (F)"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Chạy theo tham số nếu có N, R, W; nếu không thì chạy tương tác.

    Trả về mã thoát của tiến trình.
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.n is None and args.r is None and args.w is None:
            result = run_interactive()
        elif args.n is None or args.r is None or args.w is None:
            parser.error("--n, --r and --w must be provided together")
            return 2
        else:
            result = analyze(args.n, args.r, args.w, args.failed_nodes)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(format_report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())