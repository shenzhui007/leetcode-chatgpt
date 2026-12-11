from typing import List

class BookMyShow:
    def __init__(self, n: int, m: int):
        self.seats = m
        self.first = 0
        self.base = 1 << (n - 1).bit_length()
        self.total = [0] * (2 * self.base)
        self.largest = self.total[:]
        for row in range(n):
            self.total[self.base + row] = m
            self.largest[self.base + row] = m
        for i in range(self.base - 1, 0, -1):
            self._combine(i)

    def _combine(self, i):
        left, right = 2 * i, 2 * i + 1
        self.total[i] = self.total[left] + self.total[right]
        self.largest[i] = max(self.largest[left], self.largest[right])

    def _reserve(self, row, count):
        i = self.base + row
        self.total[i] -= count
        self.largest[i] = self.total[i]
        while i > 1:
            i //= 2
            self._combine(i)

    def _available_through(self, row):
        left, right = self.base, self.base + row + 1
        available = 0
        while left < right:
            if left % 2:
                available += self.total[left]
                left += 1
            if right % 2:
                right -= 1
                available += self.total[right]
            left //= 2
            right //= 2
        return available

    def gather(self, k: int, maxRow: int) -> List[int]:
        if self.largest[1] < k:
            return []
        i = 1
        while i < self.base:
            i *= 2
            if self.largest[i] < k:
                i += 1
        row = i - self.base
        if row > maxRow:
            return []
        start = self.seats - self.total[i]
        self._reserve(row, k)
        return [row, start]

    def scatter(self, k: int, maxRow: int) -> bool:
        if self._available_through(maxRow) < k:
            return False
        while k:
            available = self.total[self.base + self.first]
            take = min(k, available)
            if take:
                self._reserve(self.first, take)
                k -= take
            if take == available:
                self.first += 1
        return True
