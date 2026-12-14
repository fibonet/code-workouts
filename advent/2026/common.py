"""common fixtures go here"""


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
