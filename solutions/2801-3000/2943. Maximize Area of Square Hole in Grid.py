from typing import List


class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: List[int], vBars: List[int]) -> int:
        def span(bars):
            ordered = sorted(bars)
            run = best = 1
            for i in range(1, len(ordered)):
                run = run + 1 if ordered[i] == ordered[i - 1] + 1 else 1
                best = max(best, run)
            return best + 1

        return min(span(hBars), span(vBars)) ** 2
