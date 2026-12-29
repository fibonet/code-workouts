#!/usr/bin/env python3
"""Day 6, Obscured Airfield"""

from collections import defaultdict, deque
from pprint import pprint

from common import read_in, read_multi_expected


def print_grid(matrix):
    print("----" * (1 + len(matrix)))
    for row in matrix:
        print("|", ",".join(row), "|")
    print("----" * (1 + len(matrix)))


def build_connections(values):
    connections = defaultdict(set)

    for instructions in values:
        left, sep, right = instructions.partition("-")
        assert sep, f"unexpected format {instructions=}"
        left = int(left)
        for to in map(int, right.split(",")):
            connections[left].add(to)
            connections[to].add(left)
    return connections


def walk_back(trail, node):
    last = node
    path = list([node])
    while nx := trail[last]:
        path.append(nx)
        last = nx
    return path


def find_middle(connections):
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


def find_shortest(start, targets, connections):
    paths = dict()
    probes = deque([start])
    trail = {start: None}

    while probes:
        node = probes.popleft()

        if node in targets:
            paths[node] = walk_back(trail, node)

        for neighbour in connections[node]:
            if neighbour not in trail:
                trail[neighbour] = node
                probes.append(neighbour)  # bfs

    return paths


def orientations(corners):
    for sequence in (corners, corners[::-1]):
        for i in range(4):
            yield sequence[i:] + sequence[:i]


def find_target_coords(target, starting_nodes, connections):
    corners = list(k for k, val in connections.items() if len(val) == 2)
    assert len(corners) == 4

    start = corners[0]
    targets = set(corners[1:])

    paths = find_shortest(start, targets, connections)
    print("paths to", start, paths)

    ordered_corners = list(paths.keys())
    size = len(paths[ordered_corners[0]])
    layout = [[""] * size for _ in range(size)]

    print("pivot", start, "rest", ordered_corners)

    top_side = paths[ordered_corners[0]]
    left_side = paths[ordered_corners[1]]
    print(f"{top_side=}, {left_side=}")

    # INFO: fill in known coordinates
    for i, node in enumerate(top_side):
        row = 0
        col = size - 1 - i
        layout[row][col] = f"{node:3}"

    for j, node in enumerate(left_side):
        col = 0
        row = size - 1 - j
        layout[row][col] = f"{node:3}"

    print_grid(layout)

    return None


def solve_easy():
    for expected, values in read_multi_expected(6, "easy"):
        connections = build_connections(values)
        actual = find_middle(connections)
        assert actual == int(expected), f"{actual=} is not {expected=}"


def solve_normal():
    content = read_in(6, "normal")
    values = content.splitlines()
    connections = build_connections(values)
    result = find_middle(connections)
    print(f"Solution {result:,}")


def solve_easy_layout():
    starting_nodes = (
        (1, (11, 20)),
        (2, (10, 22)),
        (3, (12, 20)),
    )
    expected = 12, 22

    for _, values in read_multi_expected(6, "easy"):
        connections = build_connections(values)
        actual = find_target_coords(7, starting_nodes, connections)
        assert actual == expected, f"{actual=} is not {expected=}"


def solve_normal_layout():
    starting_nodes = (
        (1, (47, 30)),
        (2, (29, 59)),
        (3, (56, 35)),
    )

    content = read_in(6, "normal")
    values = content.splitlines()
    connections = build_connections(values)
    actual = find_target_coords(2026, starting_nodes, connections)
    print(f"{actual}")


if __name__ == "__main__":
    print(__doc__)
    print("^" * len(__doc__))
    # solve_easy()
    # solve_normal()
    solve_easy_layout()
    solve_normal_layout()
