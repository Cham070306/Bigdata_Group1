"""Consistent hashing based on Lecture 03, Listing 2.1."""

import bisect
import hashlib


class HashRing:
    """Map sorted virtual positions to their physical owners."""

    def __init__(self, virtual_nodes: int = 32):
        if type(virtual_nodes) is not int or virtual_nodes < 1:
            raise ValueError("virtual_nodes must be a positive integer")
        self.vn = virtual_nodes
        self.points: list[int] = []
        self.owners: dict[int, str] = {}

    def _hash(self, value: str) -> int:
        digest = hashlib.sha256(value.encode()).digest()
        return int.from_bytes(digest[:8], "big")

    def add_node(self, node: str) -> None:
        if not node or node in self.owners.values():
            raise ValueError("Expected a nonempty, unique node name")
        # Validate the entire batch before changing the ring.
        positions = [self._hash(f"{node}#{i}") for i in range(self.vn)]
        unique = set(positions)
        if len(unique) != self.vn or not unique.isdisjoint(self.owners):
            raise ValueError(f"Hash position collision for {node}")
        for p in positions:
            bisect.insort(self.points, p)
            self.owners[p] = node

    def locate(self, key: str) -> str:
        if not self.points:
            raise ValueError("Cannot locate a key on an empty ring")
        pos = bisect.bisect_left(self.points, self._hash(key))
        return self.owners[self.points[pos % len(self.points)]]
