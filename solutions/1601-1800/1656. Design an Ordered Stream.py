from typing import List

class OrderedStream:
    def __init__(self, n: int):
        self.values = [None] * n
        self.next = 0

    def insert(self, idKey: int, value: str) -> List[str]:
        self.values[idKey - 1] = value
        start = self.next
        while self.next < len(self.values) and self.values[self.next] is not None:
            self.next += 1
        return self.values[start:self.next]
