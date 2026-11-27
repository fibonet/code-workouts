from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest

from bounded_queue import BoundedQueue

TIMEOUT = 3


@pytest.mark.parametrize("size", [0, -1])
def test_invalid_capacity(size):
    with pytest.raises(ValueError):
        BoundedQueue(size)


def test_fifo_order():
    queue = BoundedQueue(2)
    queue.put("a")
    queue.put("b")

    assert queue.get() == "a"
    assert queue.get() == "b"


def observe_wait(monkeypatch, condition):
    waiting = Event()
    original_wait = condition.wait

    def wait():
        waiting.set()
        if not original_wait(timeout=TIMEOUT):
            raise TimeoutError("Queue waiter did not receive a notification")
        return True

    monkeypatch.setattr(condition, "wait", wait)
    return waiting


def test_get_waits_for_an_item(monkeypatch):
    queue = BoundedQueue(1)
    waiting = observe_wait(monkeypatch, queue.not_empty)

    with ThreadPoolExecutor(max_workers=1) as pool:
        consumer = pool.submit(queue.get)
        assert waiting.wait(TIMEOUT), "Consumer did not wait on the empty queue"
        queue.put("a")
        assert consumer.result(timeout=TIMEOUT) == "a"


def test_put_waits_for_space(monkeypatch):
    queue = BoundedQueue(1)
    queue.put("a")
    waiting = observe_wait(monkeypatch, queue.not_full)

    with ThreadPoolExecutor(max_workers=1) as pool:
        producer = pool.submit(queue.put, "b")
        assert waiting.wait(TIMEOUT), "Producer did not wait on the full queue"
        assert queue.get() == "a"
        producer.result(timeout=TIMEOUT)

    assert queue.get() == "b"
