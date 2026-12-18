#!/usr/bin/env python3
"""way me out"""

from common import read_in


def solve(values):
    print("got", values)
    return 1


def main():
    values = read_in(4, "easy").split()
    result = solve(values)
    assert result == 1


if __name__ == "__main__":
    print(__doc__)
    main()