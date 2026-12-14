from typing import List


class Solution:
    def minChanges(self, nums: List[int], k: int) -> int:
        pairs = len(nums) // 2
        matches = [0] * (k + 1)
        expires = [0] * (k + 2)
        for i in range(pairs):
            a, b = sorted((nums[i], nums[-1 - i]))
            matches[b - a] += 1
            expires[max(k - a, b) + 1] += 1
        cost = best = pairs
        for d in range(k + 1):
            cost += expires[d]
            best = min(best, cost - matches[d])
        return best
