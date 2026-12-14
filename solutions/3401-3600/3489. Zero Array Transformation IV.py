from typing import List


class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        reach = [1]*len(nums)
        targets = [1 << x for x in nums]
        missing = {i for i, x in enumerate(nums) if x}
        if not missing:
            return 0
        for step, (l, r, v) in enumerate(queries, 1):
            for i in range(l, r+1):
                if i in missing:
                    reach[i] |= reach[i] << v
                    reach[i] &= 2*targets[i]-1
                    if reach[i] & targets[i]:
                        missing.remove(i)
            if not missing:
                return step
        return -1
