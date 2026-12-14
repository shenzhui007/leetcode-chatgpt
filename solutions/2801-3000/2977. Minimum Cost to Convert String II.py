from math import inf
from typing import List


class Solution:
    def minimumCost(self, source: str, target: str, original: List[str],
                    changed: List[str], cost: List[int]) -> int:
        words = set(original) | set(changed)
        index = {word: i for i, word in enumerate(words)}
        lengths = sorted({len(word) for word in words})
        size = len(words)
        dist = [[inf] * size for _ in range(size)]
        for i in range(size):
            dist[i][i] = 0
        for a, b, price in zip(original, changed, cost):
            i, j = index[a], index[b]
            dist[i][j] = min(dist[i][j], price)

        # Chain any number of conversions on exactly the same interval.
        for k in range(size):
            for row in dist:
                if row[k] == inf:
                    continue
                for j in range(size):
                    row[j] = min(row[j], row[k] + dist[k][j])

        # Combine disjoint converted intervals and unchanged characters.
        n = len(source)
        dp = [0] + [inf] * n
        for i in range(n):
            if dp[i] == inf:
                continue
            if source[i] == target[i]:
                dp[i + 1] = min(dp[i + 1], dp[i])
            for length in lengths:
                j = i + length
                if j > n:
                    break
                a = index.get(source[i:j])
                b = index.get(target[i:j])
                if a is not None and b is not None:
                    dp[j] = min(dp[j], dp[i] + dist[a][b])
        return dp[n] if dp[n] < inf else -1
