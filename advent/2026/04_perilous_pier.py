#!/usr/bin/env python3
"""Day 4, Perilous Pier"""

from collections import deque
from itertools import cycle, islice, product

from common import read_in, read_multi_expected


def matches(pattern, code):
    for left, right in zip(islice(cycle(pattern), len(code)), code):
        if right != "?" and left != right:
            return False
    return True


def solve(barcode):
    lexicon = set(iter(barcode)) - {"?"}
    m = len(lexicon)
    n = len(barcode)
    if not lexicon:
        return 1

    print(m, n, lexicon)

    for ln in range(m, n + 1):
        pattern = list(barcode[:ln])
        # print(pattern, "has", pattern.count("?"), "?")
        if q := pattern.count("?"):
            for opt in product(lexicon, repeat=q):
                pick = iter(opt)
                option = [c if c != "?" else next(pick) for c in pattern]
                if matches(option, barcode):
                    return len(option)
        else:
            if matches(pattern, barcode):
                return len(pattern)

    return n


def solve_easy():
    for expected, values in read_multi_expected(4, "easy"):
        actual = solve(values[0])
        assert actual == int(expected), (
            f"{values} has failed with {actual=}, instead of {expected=}"
        )
        print(f"{values} passed with {actual}.")


def solve_normal():
    values = read_in(4, "normal")
    result = sum(solve(bc) for bc in values.splitlines())
    print(f"Solution {result:,}")


def alt_solve(barcode):
    lexicon = set(iter(barcode)) - {"?"}
    m = len(lexicon)
    n = len(barcode)
    if not lexicon:
        return 1

    print(m, n, lexicon)

    def position_fits(i, ln):
        capture = {barcode[j] for j in range(i, n, ln)}
        return len(capture - {"?"}) <= 1

    for ln in range(m, n + 1):
        if all(position_fits(i, ln) for i in range(ln + 1)):
            print(f"a pattern with length {ln} fits")
            return ln

    return n


def solve_semi():
    values = read_in(4, "normal")
    barcode = "".join(values.splitlines())
    print("solving", barcode)
    result = alt_solve(barcode)
    print(f"Solution {result:,}")


if __name__ == "__main__":
    print(__doc__)
    print("^" * len(__doc__))
    solve_easy()
    solve_normal()
    solve_semi()

