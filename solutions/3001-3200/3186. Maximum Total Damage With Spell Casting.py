from typing import List


class Solution:
    def maximumTotalDamage(self, power: List[int]) -> int:
        from collections import Counter
        counts = Counter(power)
        values = sorted(counts)
        dp = [0]
        left = 0
        for x in values:
            while values[left] < x - 2:
                left += 1
            dp.append(max(dp[-1], dp[left] + x * counts[x]))
        return dp[-1]
