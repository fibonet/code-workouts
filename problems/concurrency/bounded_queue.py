from collections import deque
from threading import Condition, Lock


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


if __name__ == "__main__":
    print("This module should be imported, running it will only test itself")
