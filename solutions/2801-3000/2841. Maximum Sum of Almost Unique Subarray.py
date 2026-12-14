from typing import List


class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        counts = {}
        total = best = 0
        for i, x in enumerate(nums):
            counts[x] = counts.get(x, 0) + 1
            total += x
            if i >= k:
                old = nums[i - k]
                total -= old
                counts[old] -= 1
                if counts[old] == 0:
                    del counts[old]
            if i + 1 >= k and len(counts) >= m:
                best = max(best, total)
        return best
