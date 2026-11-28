import subprocess
import sys


def test_philosophers_finish():
    subprocess.run(
        [sys.executable, "dining_philosophers.py"],
        timeout=10,
        check=True,
    )

if __name__ == "__main__":
    test_philosophers_finish()
    assert True
    print("Test passed! \\o/")
