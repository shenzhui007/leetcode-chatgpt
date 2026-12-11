from typing import List
from functools import lru_cache

class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        full = (1 << len(nums))-1
        @lru_cache(None)
        def dfs(mask, cur):
            if mask == full:
                return True
            prev = -1
            for i,x in enumerate(nums):
                if mask >> i & 1 or x == prev or cur+x>target:
                    continue
                if dfs(mask | 1<<i, (cur+x)%target):
                    return True
                prev=x
                if cur == 0 or cur+x == target:
                    break
            return False
        return dfs(0,0)
