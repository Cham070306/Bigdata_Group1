import pytest
from exercise_1.experiment import generate_cases, run_experiment
from exercise_1.quorum_calculator import (
    analyze,
    calculate_fault_tolerance,
    check_availability,
    check_overlap,
    validate_inputs,
)


# Validation
@pytest.mark.parametrize(
    "n, r, w, f",
    [
        (0, 1, 1, 0),      # N = 0
        (-3, 1, 1, 0),     # N âm
        (3, 0, 1, 0),      # R = 0
        (3, -1, 1, 0),     # R âm
        (3, 1, 0, 0),      # W = 0
        (3, 4, 1, 0),      # R > N
        (3, 1, 4, 0),      # W > N
        (3, 1, 1, -1),     # F âm
        (3, 1, 1, 4),      # F > N
        (3, 1.5, 1, 0),    # R không nguyên
        (3, 1, "2", 0),    # W không nguyên
    ],
)
def test_invalid_inputs_raise(n, r, w, f):
    with pytest.raises(ValueError):
        validate_inputs(n, r, w, f)


# Overlap
@pytest.mark.parametrize(
    "n, r, w, expected",
    [
        (5, 2, 2, False),  # R + W < N
        (5, 2, 3, False),  # R + W = N
        (5, 3, 3, True),   # R + W > N
    ],
)
def test_overlap(n, r, w, expected):
    assert check_overlap(n, r, w) is expected


# Availability: (N, R, W, F) -> (read, write, both)
@pytest.mark.parametrize(
    "n, r, w, f, expected",
    [
        (5, 3, 3, 0, (True, True, True)),    # không lỗi
        (5, 3, 3, 1, (True, True, True)),    # một lỗi, còn đủ
        (5, 3, 3, 2, (True, True, True)),    # hai lỗi, còn vừa đủ (A = 3)
        (5, 4, 4, 2, (False, False, False)), # hai lỗi, không đủ quorum (A = 3 < 4)
        (3, 3, 1, 1, (False, True, False)),  # đọc không đủ, ghi đủ
        (3, 1, 3, 2, (True, False, False)),  # đọc đủ, ghi không đủ
    ],
)
def test_availability(n, r, w, f, expected):
    result = check_availability(n, r, w, f)
    assert (
        result["read_available"],
        result["write_available"],
        result["both_available"],
    ) == expected


# Fault tolerance
@pytest.mark.parametrize(
    "n, r, w, expected",
    [
        (5, 3, 3, {"max_read_failures": 2, "max_write_failures": 2, "max_both_failures": 2}),
        (7, 4, 4, {"max_read_failures": 3, "max_write_failures": 3, "max_both_failures": 3}),
        (5, 1, 5, {"max_read_failures": 4, "max_write_failures": 0, "max_both_failures": 0}),
    ],
)
def test_fault_tolerance(n, r, w, expected):
    assert calculate_fault_tolerance(n, r, w) == expected


# Hand-calculated worked examples
def test_n5_r2_w2_f0_matches_hand_calculation():
    row = analyze(5, 2, 2, 0)
    assert row["overlap"] is False
    assert row["max_read_failures"] == 3
    assert row["max_write_failures"] == 3
    assert row["max_both_failures"] == 3


# Experiment
def test_experiment_has_249_unique_cases():
    cases = generate_cases()
    assert len(cases) == 249
    assert len(set(cases)) == 249


def test_experiment_rows_match_rules():
    for row in run_experiment():
        n, r, w, f = row["n"], row["r"], row["w"], row["failed_nodes"]
        active = n - f
        assert row["overlap"] == (r + w > n)
        assert row["read_available"] == (active >= r)
        assert row["write_available"] == (active >= w)
        assert row["both_available"] == (active >= max(r, w))
        assert row["max_both_failures"] == n - max(r, w)