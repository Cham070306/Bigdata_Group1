"""Check ring boundaries, physical ownership, exports and chart data."""

import pytest

from exercise_3 import experiment as exp
from exercise_3.hash_ring import HashRing
from exercise_3.visualization import (
    distribution_chart, movement_chart, read_rows,
)


def test_listing_default():
    ring = HashRing()
    ring.add_node("node-a")
    assert ring.vn == len(ring.points) == 32


@pytest.mark.parametrize("key,before,after", [
    ("veh-001", "node-b", "node-d"),
    ("veh-002", "node-c", "node-c"),
])
def test_listing_examples(key, before, after):
    """Reproduce the two examples on Lecture 03, slide 16."""
    ring = HashRing(virtual_nodes=64)
    for node in ("node-a", "node-b", "node-c"):
        ring.add_node(node)
    assert ring.locate(key) == before
    ring.add_node("node-d")
    assert ring.locate(key) == after


def test_hash_and_positions():
    ring = HashRing(2)
    assert ring._hash("abc") == ring._hash("abc") == 0xBA7816BF8F01CFEA
    ring.add_node("node-a")
    assert ring.points == sorted([ring._hash("node-a#0"), ring._hash("node-a#1")])


@pytest.mark.parametrize("vn", [0, -1, 1.5, True])
def test_invalid_count(vn):
    with pytest.raises(ValueError):
        HashRing(vn)


def test_empty_and_duplicate():
    ring = HashRing(1)
    with pytest.raises(ValueError):
        ring.locate("key")
    ring.add_node("a")
    with pytest.raises(ValueError):
        ring.add_node("a")


def test_boundary_and_collision(monkeypatch):
    ring = HashRing(1)
    positions = {"a#0": 10, "b#0": 20, "c#0": 10,
                 "equal": 10, "middle": 11, "wrap": 21}
    monkeypatch.setattr(ring, "_hash", positions.__getitem__)
    ring.add_node("b")
    ring.add_node("a")
    assert ring.locate("equal") == "a"
    assert ring.locate("middle") == "b"
    assert ring.locate("wrap") == "a"
    with pytest.raises(ValueError, match="collision"):
        ring.add_node("c")
    assert ring.owners == {10: "a", 20: "b"}


@pytest.mark.parametrize("vn", [1, 8, 64])
def test_scale_out(vn):
    assert len(exp.KEYS) == len(set(exp.KEYS)) == 10000
    assert exp.KEYS[0] == "veh-00001" and exp.KEYS[-1] == "veh-10000"
    ring = HashRing(vn)
    for node in exp.INITIAL:
        ring.add_node(node)
    original = ring.owners.copy()
    assert len(original) == 3 * vn
    before = [ring.locate(k) for k in exp.KEYS]
    ring.add_node("node-d")
    assert len(ring.points) == 4 * vn
    assert original.items() <= ring.owners.items()
    after = [ring.locate(k) for k in exp.KEYS]
    assert all(b in exp.INITIAL and a in (b, "node-d")
               for b, a in zip(before, after))
    summary, rows = exp.measure(vn)
    moved = sum(b != a for b, a in zip(before, after))
    assert moved == summary["moved_keys"] == after.count("node-d")
    assert moved + summary["unchanged_keys"] == 10000
    assert 0 <= summary["movement_rate"] == moved / 100 <= 100
    for stage, owners, n in [("Before", before, 3), ("After", after, 4)]:
        group = [r for r in rows if r["stage"] == stage]
        assert len(group) == n
        assert sum(r["key_count"] for r in group) == 10000
        for row in group:
            assert row["key_count"] == owners.count(row["node"])
            assert row["key_percentage"] == row["key_count"] / 100
        peak = max(r["key_count"] for r in group)
        assert summary[f"imbalance_{stage.lower()}"] == pytest.approx(peak * n / 10000)


def test_zero_load(monkeypatch):
    monkeypatch.setattr(exp, "KEYS", ("veh-00001",))
    summary, rows = exp.measure(1)
    assert sum(r["key_count"] == 0 for r in rows) == 5
    assert summary["imbalance_before"] == 3
    assert summary["imbalance_after"] == 4


def test_exports_and_charts(tmp_path):
    exp.run(tmp_path)
    files = [tmp_path / name for name in (
        "hashing_results.csv", "distribution_results.csv")]
    first = [path.read_bytes() for path in files]
    exp.run(tmp_path)
    assert first == [path.read_bytes() for path in files]
    summary, rows = map(read_rows, files)
    assert [r["virtual_nodes"] for r in summary] == ["1", "8", "64"]
    assert len(rows) == 21
    bars = movement_chart(summary).axes[0].patches
    assert [bar.get_height() for bar in bars] == [
        float(r["movement_rate"]) for r in summary]
    segments = distribution_chart(rows).axes[0].patches
    expected = [float(r["key_percentage"]) for stage in ("Before", "After")
                for r in rows if r["stage"] == stage]
    assert [bar.get_width() for bar in segments] == pytest.approx(expected)
