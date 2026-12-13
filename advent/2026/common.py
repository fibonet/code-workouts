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
