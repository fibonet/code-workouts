from collections import deque
from concurrent.futures import ThreadPoolExecutor
from random import randint, random
from threading import Condition, Lock
from time import monotonic, sleep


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

    def get(self):
        with self.not_empty:
            while not self.queue:
                self.not_empty.wait()
            value = self.queue.pop()
            self.not_full.notify()
            return value

    def put(self, value):
        with self.not_full:
            while len(self.queue) >= self.size:
                self.not_full.wait()
            self.queue.appendleft(value)
            self.not_empty.notify()


def randomizer(arena: BoundedQueue, length: int, wid: int):
    print(f"minion {wid:4} will work for {length} seconds")

    value = None
    deadline = monotonic() + length
    while monotonic() < deadline:
        w1, w2 = random() / 10, random() / 10

        sleep(w1)
        value = randint(0, 1000)
        arena.put(value)

        sleep(w2)
        value = arena.get()

    print(f"minion {wid:4} terminated, with last {value} word.")


if __name__ == "__main__":
    print("This module should be imported, running it will only test itself")

    minions = 1000
    duration = 10
    arena = BoundedQueue(5)

    with ThreadPoolExecutor(max_workers=minions) as executor:
        print(f"Firing up {minions} fighters to push and pull")
        futures = [
            executor.submit(randomizer, arena, duration, i + 1) for i in range(minions)
        ]
        for future in futures:
            future.result()

    print(arena.queue)
