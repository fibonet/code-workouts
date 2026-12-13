#!/usr/bin/env python3
"""say here everything"""

import pytest
from common import easy_in

def test_easy():
    print()

    values = easy_in(0).split()
    assert values

    print()


if __name__ == "__main__":
    print(__doc__)
    pytest.main()
