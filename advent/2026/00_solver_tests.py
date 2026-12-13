"""
say here everything
"""

import pytest

A_DAY = 00


@pytest.fixture
def easy_in() -> str:
    buffer = ""

    with open(f"in_easy_{A_DAY:02}.txt", "rt") as f:
        buffer = f.read()

    return buffer.strip()


def test_easy(easy_in):
    values = easy_in.split()

    print()
    print("got", values)

    print()
    assert values


if __name__ == "__main__":
    print("running")
