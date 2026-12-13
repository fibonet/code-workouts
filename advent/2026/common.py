"""common fixtures go here"""


def easy_in(day: int) -> str:
    buffer = ""
    with open(f"in_easy_{day:02}.txt", "rt") as f:
        buffer = f.read()
    return buffer.strip()

def normal_in(day: int) -> str:
    buffer = ""
    with open(f"in_normal_{day:02}.txt", "rt") as f:
        buffer = f.read()
    return buffer.strip()
