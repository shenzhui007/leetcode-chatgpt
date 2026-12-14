from typing import List


class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        a = [x for x in nums if x >= 0]
        if not a:
            return nums
        k %= len(a)
        it = iter(a[k:]+a[:k])
        return [x if x < 0 else next(it) for x in nums]
