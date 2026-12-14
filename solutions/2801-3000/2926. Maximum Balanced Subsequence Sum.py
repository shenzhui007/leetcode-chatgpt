from typing import List


class Solution:
    def maxBalancedSubsequenceSum(self, nums: List[int]) -> int:
        keys = sorted({x - i for i, x in enumerate(nums)})
        rank = {key: i for i, key in enumerate(keys, 1)}
        tree = [0] * (len(keys) + 1)
        best = nums[0]
        for i, x in enumerate(nums):
            # A predecessor j is eligible when nums[j] - j <= x - i.
            pos = rank[x - i]
            j = pos
            previous = 0
            while j:
                previous = max(previous, tree[j])
                j -= j & -j

            score = previous + x
            best = max(best, score)
            j = pos
            while j < len(tree):
                tree[j] = max(tree[j], score)
                j += j & -j
        return best
