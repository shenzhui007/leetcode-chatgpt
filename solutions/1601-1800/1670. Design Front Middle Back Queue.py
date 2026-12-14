from collections import deque

class FrontMiddleBackQueue:
    def __init__(self):
        self.left = deque()
        self.right = deque()

    def _balance(self):
        if len(self.left) > len(self.right) + 1:
            self.right.appendleft(self.left.pop())
        elif len(self.right) > len(self.left):
            self.left.append(self.right.popleft())

    def pushFront(self, val: int) -> None:
        self.left.appendleft(val)
        self._balance()

    def pushMiddle(self, val: int) -> None:
        if len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())
        self.left.append(val)

    def pushBack(self, val: int) -> None:
        self.right.append(val)
        self._balance()

    def popFront(self) -> int:
        if not self.left:
            return -1
        value = self.left.popleft()
        self._balance()
        return value

    def popMiddle(self) -> int:
        if not self.left:
            return -1
        value = self.left.pop()
        self._balance()
        return value

    def popBack(self) -> int:
        if not self.left:
            return -1
        value = self.right.pop() if self.right else self.left.pop()
        self._balance()
        return value
