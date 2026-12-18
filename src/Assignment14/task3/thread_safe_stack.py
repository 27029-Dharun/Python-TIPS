"""Implementation of a thread safe stack."""

import threading


class ThreadSafeStack[T]:
    """Contains the implementation of the thread safe stack."""

    def __init__(self) -> None:
        """Initilizes the stack."""
        self._stack: list[T] = []
        self._lock = threading.Lock()

    def push(self, data: T) -> None:
        """Pushes the element in the stack.

        Args:
            data (Any): The element to be pushed.
        """
        with self._lock:
            self._stack.append(data)

    def pop(self) -> T:
        """Pop the element from the stack.

        Returns:
            Any: returns the element poped.
        """
        with self._lock:
            return self._stack.pop()

    def size(self) -> int:
        """The size of the stack.

        Returns:
            int: The size of the stack.
        """
        with self._lock:
            return self._stack.count()


def worker(stack: ThreadSafeStack) -> None:
    """Perform push and pop operations on a shared stack."""
    for i in range(5):
        print("Performing operation in stack from", threading.current_thread().name)
        stack.push(i)
        stack.pop()


def main() -> None:
    """Stack implementation."""
    stack = ThreadSafeStack()

    threads = [
        threading.Thread(target=worker, args=(stack,), name=f"Worker-{index + 1}")
        for index in range(6)
    ]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()


if __name__ == "__main__":
    main()
