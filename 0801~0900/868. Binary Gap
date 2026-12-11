class Solution:
    def binaryGap(self, n: int) -> int:
        previous = -1
        best = position = 0
        while n:
            if n & 1:
                if previous != -1:
                    best = max(best, position - previous)
                previous = position
            n >>= 1
            position += 1
        return best
