from collections import deque
from concurrent.futures import ThreadPoolExecutor
from random import random
from threading import Condition, Lock
from time import sleep


class BoundedQueue:
    """Thread safe queue that blocks on both get and put"""

    def __init__(self, size: int) -> None:
        if size <= 0:
            raise ValueError("Queue must have at least one item")

        self.size = size
        self.queue = deque(maxlen=size)
        self.safe = Lock()
        self.not_empty = Condition(self.safe)
        self.not_full = Condition(self.safe)

    def is_empty(self):
        return len(self.queue) == 0

    def pop(self):
        with self.not_empty:
            while not self.queue:
                self.not_empty.wait()
            value = self.queue.pop()
            self.not_full.notify()
            return value

    def push(self, value):
        with self.not_full:
            while len(self.queue) >= self.size:
                self.not_full.wait()
            self.queue.appendleft(value)
            self.not_empty.notify()


def producer(wid: int, arena: BoundedQueue, length: int):
    print(f"fired up producer {wid}", flush=True)

    for i in range(length):
        delay = random() / 100
        sleep(delay)
        arena.push((wid, i))

    print(f"producer {wid} terminated")


def consumer(wid: int, arena: BoundedQueue, length: int, seen: set):
    print(f"fired up consumer {wid}", flush=True)

    for _ in range(length):
        delay = random() / 100
        sleep(delay)
        value = arena.pop()
        seen.add(value)

    print(f"consumer {wid} terminated")


if __name__ == "__main__":
    print("This module should be imported, running it will only test itself")

    minions = 50
    iterations = 100
    arena = BoundedQueue(20)
    seen = set()

    with ThreadPoolExecutor(max_workers=minions * 2) as executor:
        print(f"Firing up {minions} pushers")
        futures = [
            executor.submit(producer, i + 1, arena, iterations) for i in range(minions)
        ]
        print(f"Firing up {minions} poppers")
        futures.extend(
            executor.submit(consumer, i + 1, arena, iterations, seen)
            for i in range(minions)
        )

        for future in futures:
            future.result()

    print("---------------------")
    assert arena.is_empty()
    assert len(seen) == minions * iterations
    print(f"Test passed for {minions} pushers and {minions} poppers.")
    print(f"And found {len(seen)} unique sequences on the board.")
