from collections import Counter
from typing import List

class Solution:
    def minChanges(self, nums: List[int], k: int) -> int:
        states = 1 << 10
        dp = [len(nums) + 1] * states
        dp[0] = 0
        for offset in range(k):
            group = nums[offset::k]
            counts = Counter(group)
            size = len(group)
            current = [min(dp) + size] * states
            for value, frequency in counts.items():
                cost = size - frequency
                for mask in range(states):
                    candidate = dp[mask ^ value] + cost
                    if candidate < current[mask]:
                        current[mask] = candidate
            dp = current
        return dp[0]
