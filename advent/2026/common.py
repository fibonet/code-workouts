#!/usr/bin/env python3
"""open a new day from templates"""

from pathlib import Path
from string import Template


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
    buffer = Path(f"in_{day:02}_{key}.txt").read_text().strip()

    expected = None
    values = list()
    for line in buffer.splitlines():
        line = line.strip()

        if line.lower().startswith("expected:"):
            _, expected = line.split()
        elif line:
            values.append(line)
        elif values:
            yield expected, values
            expected = None
            values = list()

    if values:
        yield expected, values


def generate_day_docs(day: int, title: str):
    print(f"Generating templates for day {args.day:02}")

    safe_title = title.strip().lower().replace(" ", "_")
    solver_source = "{day:02}_{title}.py"
    data_template_easy = "in_{day:02}_easy.txt"
    data_template_normal = "in_{day:02}_normal.txt"

    # NOTE: deal with solver source template
    solver_template = Template(
        Path(solver_source.format(day=0, title="problem")).read_text().strip()
    )
    solver_content = solver_template.substitute(day=day, title=safe_title)
    solver_path = Path(solver_source.format(day=day, title=safe_title))
    solver_path.write_text(solver_content)
    solver_path.chmod(0o755)
    print(f"Wrote {solver_source.format(day=day, title=safe_title)}")

    # NOTE: deal with data templates
    data_source = Path(data_template_easy.format(day=0))
    data_source.copy(data_template_easy.format(day=day))
    data_source = Path(data_template_normal.format(day=0))
    data_source.copy(data_template_normal.format(day=day))


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--day", type=int, required=True)
    parser.add_argument("--title", type=str)

    args = parser.parse_args()

    generate_day_docs(args.day, args.title)
