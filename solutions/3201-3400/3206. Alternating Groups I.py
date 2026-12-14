from typing import List


class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        k = 3
        n = len(colors)
        run = total = 0
        for i in range(n + k - 1):
            run = run + 1 if colors[i % n] != colors[(i - 1) % n] else 1
            if i >= k - 1 and run >= k:
                total += 1
        return total
