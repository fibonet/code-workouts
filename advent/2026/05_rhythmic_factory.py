#!/usr/bin/env python3
"""Day 5, Rhythmic Factory"""

from collections import deque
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


def play_limitted(seq: tuple) -> int:
    value: int = 0

    for op, left, right in map(parse, seq):
        new_value = None
        if op == "bksp":
            new_value = value // 10
        elif op == "oct":
            new_value = oct(value)[2:]
        elif op == "a":
            new_value = f"{value}{left}"
        elif op == "/":
            new_value = value // left
        elif op == "*":
            new_value = value * left
        elif op == "->":
            new_value = str(value).replace(str(left), str(right))
        else:
            raise ValueError(f"{op} is invalid")

        if isinstance(new_value, int):
            if new_value > 9999:
                raise StopIteration("exceeded 4 digits")
            elif new_value == 0:
                raise StopIteration("returned to 0")
            elif new_value == value:
                raise StopIteration("no effect")
        elif isinstance(new_value, str):
            if len(new_value) > 4:
                raise StopIteration("exceeded 4 digits")
            new_value = int(new_value)
            if new_value == 0:
                raise StopIteration("returned to 0")
            elif new_value == value:
                raise StopIteration("no effect")

        value = new_value

    return value


def solve_limitted(values: str):
    print("working with", values)

    buttons = values.strip("[]").split("] [")
    seen = set()
    # whatever = list()

    todo: deque[tuple[str, ...]] = deque((x,) for x in buttons)
    print(todo)

    while todo:
        seq = todo.popleft()
        try:
            value = play_limitted(seq)
            if value not in seen:
                seen.add(value)
                # whatever.append((value, seq))
                for one_more in buttons:
                    todo.append(seq + (one_more,))
        except StopIteration:
            continue

    # whatever.sort()
    # print(*whatever, sep="\n")
    return sum(seen)


def solve_semi():
    for expected, values in read_multi_expected(5, "semi"):
        actual = solve_limitted(values[0])
        assert actual == int(expected), f"{actual=:,} is not {int(expected):,}"
        print(f"Passed with {actual=:,}")


def solve_hard():
    values = read_in(5, "normal")
    result = solve(values)
    print(f"Solution {result:,}")


if __name__ == "__main__":
    print(__doc__)
    print("^" * len(__doc__))
    solve_easy()
    solve_normal()
    solve_semi()
    solve_hard()
