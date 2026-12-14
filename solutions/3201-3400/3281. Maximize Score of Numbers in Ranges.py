from typing import List


class Solution:
    def maxPossibleScore(self, start: List[int], d: int) -> int:
        a = sorted(start)
        low, high = 0, (a[-1] + d - a[0]) // (len(a) - 1)
        while low < high:
            gap = (low + high + 1) // 2
            last = a[0]
            for x in a[1:]:
                last = max(x, last + gap)
                if last > x + d:
                    high = gap - 1
                    break
            else:
                low = gap
        return low
