from typing import List


class Solution:
    def minimumCost(self, target: str, words: List[str], costs: List[int]) -> int:
        by_size = {}
        for word, cost in zip(words, costs):
            group = by_size.setdefault(len(word), {})
            group[word] = min(cost, group.get(word, cost))
        inf = 10**18
        dp = [0] + [inf] * len(target)
        for end in range(1, len(dp)):
            best = inf
            for size, group in by_size.items():
                start = end - size
                if start >= 0 and dp[start] < best:
                    best = min(best, dp[start] + group.get(target[start:end], inf))
            dp[end] = best
        return dp[-1] if dp[-1] < inf else -1
