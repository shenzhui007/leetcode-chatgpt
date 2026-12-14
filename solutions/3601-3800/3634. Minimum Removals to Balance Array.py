from typing import List


class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        a = sorted(nums)
        left = best = 0
        for i, x in enumerate(a):
            while x > k*a[left]:
                left += 1
            best = max(best, i-left+1)
        return len(a)-best
