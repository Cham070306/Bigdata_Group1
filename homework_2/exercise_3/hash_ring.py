"""Consistent hashing based on Lecture 03, Listing 2.1."""

from bisect import bisect_left
from hashlib import sha256


class HashRing:
    """Map sorted virtual positions to their physical owners."""

    def __init__(self, vn: int):
        if type(vn) is not int or vn < 1:
            raise ValueError("vn must be a positive integer")
        self.vn = vn
        self.points: list[int] = []
        self.owners: dict[int, str] = {}

    @staticmethod
    def _hash(value: str) -> int:
        digest = sha256(value.encode("utf-8")).digest()
        return int.from_bytes(digest[:8], "big")

    def add_node(self, node: str) -> None:
        if not node or node in self.owners.values():
            raise ValueError("Expected a nonempty, unique node name")
        # Validate the entire batch before changing the ring.
        positions = {self._hash(f"{node}#{i}") for i in range(self.vn)}
        if len(positions) != self.vn or not positions.isdisjoint(self.owners):
            raise ValueError(f"Hash position collision for {node}")
        self.owners.update(dict.fromkeys(positions, node))
        self.points = sorted(self.owners)

    def locate(self, key: str) -> str:
        if not self.points:
            raise ValueError("Cannot locate a key on an empty ring")
        index = bisect_left(self.points, self._hash(key))
        if index == len(self.points):
            index = 0
        return self.owners[self.points[index]]
