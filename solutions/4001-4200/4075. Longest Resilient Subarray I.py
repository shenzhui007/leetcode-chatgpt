from typing import List


class Solution:
    def resilientSubarray(self, nums: List[int], k: int) -> int:
        best = run = 0
        prev = -1
        for x in nums:
            r = x % k
            run = run + 1 if r == prev else 1
            if (run - 1) * r % k == 0:
                best = max(best, run)
            prev = r
        return best
