from collections import deque

class MKAverage:

    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k
        self.limit = 100000
        self.counts = [0] * (self.limit + 1)
        self.sums = [0] * (self.limit + 1)
        self.window = deque()

    def _update(self, value, delta):
        index = value
        while index <= self.limit:
            self.counts[index] += delta
            self.sums[index] += delta * value
            index += index & -index

    def _smallest_sum(self, rank):
        index = total = 0
        bit = 1 << (self.limit.bit_length() - 1)
        while bit:
            candidate = index + bit
            if candidate <= self.limit and self.counts[candidate] < rank:
                rank -= self.counts[candidate]
                total += self.sums[candidate]
                index = candidate
            bit >>= 1
        return total + rank * (index + 1)

    def addElement(self, num: int) -> None:
        self.window.append(num)
        self._update(num, 1)
        if len(self.window) > self.m:
            self._update(self.window.popleft(), -1)

    def calculateMKAverage(self) -> int:
        if len(self.window) < self.m:
            return -1
        middle = self._smallest_sum(self.m - self.k) - self._smallest_sum(self.k)
        return middle // (self.m - 2 * self.k)
