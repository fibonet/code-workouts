#!/usr/bin/env python3
"""--- Day 3: Foggy Forest ---"""

from itertools import product

from common import easy_in, normal_in, read_in


def known_squares(data):
    expected = None
    square = list()

    for line in data.split("\n"):
        line = line.strip()

        if line.startswith("squares:"):
            print(line)
            _, expected = line.split()
            expected = int(expected)
        elif line:
            square.append(list(line))
        elif square:
            yield square, expected
            square = list()

    if square:
        yield square, expected


def unknown_squares(data):
    square = list()
    for line in data.split("\n"):
        line = line.strip()
        if line:
            square.append(list(line))

    if square:
        yield square


def has_square(squat: tuple[int, int, int], data: list[list[str]]):
    side, row, col = squat

    side -= 1
    corners = (
        (row, col),
        (row, col + side),
        (row + side, col),
        (row + side, col + side),
    )
    return all(data[r][c] == "#" for r, c in corners)


def count_squares(data: list[list[str]]) -> int:
    size = len(data)
    return sum(
        has_square((side, r, c), data)
        for side in range(2, size + 1)
        for r, c in product(range(size - side + 1), repeat=2)
    )


def go_easy():
    data = easy_in(3)

    for square, expected in known_squares(data):
        print("\n---\nworking on")
        print(*square, sep="\n")
        actual = count_squares(square)

        assert actual == expected, f"{actual=} is not {expected=}"


def go_normal():
    data = normal_in(3)
    for square in unknown_squares(data):
        actual = count_squares(square)
        print(f"{actual=}")


def has_square_rot(squat: tuple[int, int, int], data: list[list[str]], offset=0):
    side, row, col = squat

    side -= 1
    corners = (
        (row, col + offset),
        (row + offset, col + side),
        (row + side - offset, col),
        (row + side, col + side - offset),
    )
    # print("***********")
    # print(squat, offset)
    # print(*corners, sep="\n")
    # print("***********")
    return all(data[r][c] == "#" for r, c in corners)


def count_rotated_squares(data: list[list[str]]) -> int:
    size = len(data)
    cnt = 0
    for side in range(2, size + 1):
        for r, c, rot in product(
            range(size - side + 1),
            range(size - side + 1),
            range(side - 1),
        ):
            # print("try", (r, c), rot)
            cnt += has_square_rot((side, r, c), data, offset=rot)

    return cnt


def go_over():
    data = read_in(3, "over")

    for square, expected in known_squares(data):
        print("\n---\nworking on")
        print(*square, sep="\n")
        actual = count_rotated_squares(square)

        assert actual == expected, f"{actual=} is not {expected=}"


def go_hard():
    data = read_in(3, "normal")

    for square in unknown_squares(data):
        print("working on square of size", len(square))
        actual = count_rotated_squares(square)
        print(f"{actual=}")


if __name__ == "__main__":
    # go_easy()
    # go_normal()
    go_over()
    go_hard()
