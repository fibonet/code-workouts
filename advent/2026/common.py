#!/usr/bin/env python3
"""open a new day from templates"""


def easy_in(day: int) -> str:
    buffer = ""
    with open(f"in_{day:02}_easy.txt", "rt") as f:
        buffer = f.read()
    return buffer.strip()


def normal_in(day: int) -> str:
    buffer = ""
    with open(f"in_{day:02}_normal.txt", "rt") as f:
        buffer = f.read()
    return buffer.strip()


def read_in(day: int, key: str) -> str:
    buffer = ""
    with open(f"in_{day:02}_{key}.txt", "rt") as f:
        buffer = f.read()
    return buffer.strip()


def read_multi_expected(day: int, key: str):
    buffer = ""
    with open(f"in_{day:02}_{key}.txt", "rt") as f:
        buffer = f.read().strip()

    expected = None
    values = list()

    for line in buffer.splitlines():
        line = line.strip()

        if line.lower().startswith("expected:"):
            _, expected = line.split()
        elif line:
            values.append(line)
        else:
            yield expected, values
            expected = None
            values = list()

    if values:
        yield expected, values


def generate_day_docs(day: int):
    solver_source = "{day}_problem.py"
    data_template_easy = "in_{day}_easy.txt"
    data_template_normal = "in_{day}_normal.txt"

    with open(solver_source.format(day=00), "rt") as file:
        solver_template = file.read().strip()


    


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--day", type=int, required=True)

    args = parser.parse_args()

    print(f"Generating templates for day {args.day:02}")
