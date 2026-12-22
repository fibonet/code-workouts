#!/usr/bin/env python3
"""Day 6, Obscured Airfield"""

from collections import defaultdict, deque
from pprint import pprint

from common import read_in, read_multi_expected


def find_middle(values):
    connections = defaultdict(set)

    for instructions in values:
        left, sep, right = instructions.partition("-")
        assert sep, f"unexpected format {instructions=}"
        left = int(left)
        for to in map(int, right.split(",")):
            connections[left].add(to)
            connections[to].add(left)

    probes = deque(k for k, val in connections.items() if len(val) == 2)
    assert len(probes) == 4

    seen = set()
    node = None
    while probes:
        node = probes.popleft()
        if node not in seen:
            seen.add(node)
            probes.extend(ni for ni in connections[node] if ni not in seen)

    return node


def solve_easy():
    for expected, values in read_multi_expected(6, "easy"):
        actual = find_middle(values)
        assert actual == int(expected), f"{actual=} is not {expected=}"


def solve_normal():
    values = read_in(6, "normal")
    result = find_middle(values.splitlines())
    print(f"Solution {result:,}")


if __name__ == "__main__":
    print(__doc__)
    print("^" * len(__doc__))
    solve_easy()
    solve_normal()

