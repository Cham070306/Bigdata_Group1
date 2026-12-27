"""Measure physical ownership changes and load at scale-out."""

import csv
from collections import Counter
from pathlib import Path

from .hash_ring import HashRing

OUTPUT = Path(__file__).resolve().parent
INITIAL = ("node-a", "node-b", "node-c")
ADDED = "node-d"
CONFIGS = (1, 8, 64)
KEYS = tuple(f"veh-{i:05d}" for i in range(1, 10001))


def measure(vn: int) -> tuple[dict, list[dict]]:
    ring = HashRing(vn)
    for node in INITIAL:
        ring.add_node(node)
    before = {key: ring.locate(key) for key in KEYS}
    ring.add_node(ADDED)
    after = {key: ring.locate(key) for key in KEYS}

    total = len(KEYS)
    moved = sum(before[key] != after[key] for key in KEYS)
    summary = dict(
        virtual_nodes=vn, total_keys=total, initial_nodes=len(INITIAL),
        final_nodes=len(INITIAL) + 1, moved_keys=moved,
        unchanged_keys=total - moved, movement_rate=100 * moved / total,
    )
    distribution = []
    for stage, nodes, mapping in [
        ("Before", INITIAL, before),
        ("After", INITIAL + (ADDED,), after),
    ]:
        counts = Counter(mapping.values())
        average = total / len(nodes)
        summary[f"imbalance_{stage.lower()}"] = max(counts.values()) / average
        # Iterate over all active nodes, including those with zero keys.
        for node in nodes:
            distribution.append(dict(
                virtual_nodes=vn, stage=stage, node=node,
                key_count=counts[node], key_percentage=100 * counts[node] / total,
            ))
    return summary, distribution


def run(directory: Path = OUTPUT) -> None:
    summaries, distributions = [], []
    for vn in CONFIGS:
        summary, rows = measure(vn)
        summaries.append(summary)
        distributions.extend(rows)
    for filename, records in [
        ("hashing_results.csv", summaries),
        ("distribution_results.csv", distributions),
    ]:
        with (directory / filename).open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)


if __name__ == "__main__":
    run()
