from typing import List


class Solution:
    def countOfPairs(self, n: int, x: int, y: int) -> List[int]:
        if x > y:
            x, y = y, x
        result = [0] * n
        for i in range(1, n):
            for j in range(i + 1, n + 1):
                distance = min(j - i, abs(i - x) + 1 + abs(j - y))
                result[distance - 1] += 2
        return result
