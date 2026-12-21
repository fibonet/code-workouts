#!/usr/bin/env python3
"""Day 5, Rhythmic Factory"""

from itertools import product

from common import read_in, read_multi_expected


def parse(button: str):
    left, oper, right = button.partition("->")

    if oper:
        left = int(left)
        right = int(right)
    elif button in {"bksp", "oct"}:
        oper = button
        left = 0
        right = 0
    elif button.startswith("*"):
        oper = "*"
        left = int(button[1:])
        right = 0
    elif button.startswith("/"):
        oper = "/"
        left = int(button[1:])
        right = 0
    else:
        oper = "a"
        left = int(left)
        right = 0

    return oper, left, right


def play(seq: tuple) -> int:
    result: int = 0

    for op, left, right in map(parse, seq):
        if op == "bksp":
            if result:
                result //= 10
        elif op == "oct":
            result = int(oct(result)[2:])
        elif op == "a":
            result = int(f"{result}{left}")
        elif op == "/":
            result //= left
        elif op == "*":
            result *= left
        elif op == "->":
            result = int(str(result).replace(str(left), str(right)))
        else:
            raise ValueError(f"{op} is invalid")

    return result


def solve(values):
    print("working with", values)

    button_spec = values.strip("[]").split("] [")
    seen = set()
    whatever = list()
    for seq in product(button_spec, repeat=3):
        res = play(seq)
        if res not in seen:
            seen.add(res)
            whatever.append((res, seq))

    whatever.sort()
    print(*whatever, sep="\n")
    return sum(seen)


def solve_easy():
    for expected, values in read_multi_expected(5, "easy"):
        actual = solve(values[0])
        assert actual == int(expected), f"{actual=} is not {expected=}"


def solve_normal():
    values = read_in(5, "normal")
    result = solve(values)
    print(f"Solution {result:,}")


if __name__ == "__main__":
    print(__doc__)
    print("^" * len(__doc__))
    solve_easy()
    solve_normal()

