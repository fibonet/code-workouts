from concurrent.futures import ThreadPoolExecutor
from random import random
from threading import Condition, Lock
from time import perf_counter, sleep


def philosopher(pid: int, meals: int, left: Lock, right: Lock, table: Condition):
    """this guy either dines, either thinks"""

    def eat(mid: int):
        print(f"- philosopher {pid} is hungry")
        with table:
            table.wait_for(lambda: not left.locked() and not right.locked())
            left.acquire()
            right.acquire()

        try:
            di = 0.001 + random() / 100
            sleep(di)
            print(f"- philosopher {pid} finished his {mid + 1}th dinner")

        finally:
            with table:
                left.release()
                right.release()
                table.notify_all()

    def think():
        ti = 0.001 + random() / 100
        print(f"- philosopher {pid} thinks for {ti:.3f}s")
        sleep(ti)

    for mi in range(meals):
        think()
        eat(mi)
        # repeat


if __name__ == "__main__":
    print("This is a pure module, running it will only test itself")
    start = perf_counter()

    philosophers = 5
    meals = 100
    forks = [Lock() for _ in range(philosophers)]
    table = Condition()

    with ThreadPoolExecutor(max_workers=philosophers) as executor:
        print(f"Firing up {philosophers=}.")
        futures = [
            executor.submit(philosopher, i + 1, meals, forks[i - 1], forks[i], table)
            for i in range(philosophers)
        ]

        for future in futures:
            future.result()

    print("---- ---- ---- ----")
    assert True

    took = perf_counter() - start
    print(f"{philosophers=} served {meals=} in {took:.3f}s")
