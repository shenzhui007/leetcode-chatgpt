from typing import List


class Solution:
    def maximizeTheProfit(self, n: int, offers: List[List[int]]) -> int:
        ending = [[] for _ in range(n)]
        for start, end, gold in offers:
            ending[end].append((start, gold))

        # best[i] uses only houses with indices strictly less than i.
        best = [0] * (n + 1)
        for end in range(n):
            best[end + 1] = best[end]
            for start, gold in ending[end]:
                best[end + 1] = max(best[end + 1], best[start] + gold)
        return best[n]
