#!/usr/bin/env python3
"""Day ${day}, ${title}"""

from common import read_in, read_multi_expected


def solve(values):
    print("got", values)
    return 1


def solve_easy():
    for expected, values in read_multi_expected(${day}, "easy"):
        actual = solve(values)
        assert actual == int(expected), f"{actual=} is not {expected=}"


def solve_normal():
    values = read_in(${day}, "normal")
    result = solve(values)
    print(f"Solution {result:,}")


if __name__ == "__main__":
    print(__doc__)
    print("^" * len(__doc__))
    solve_easy()
    solve_normal()

