from typing import List

class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        if valueDiff < 0: return False
        buckets = {}
        for i, n in enumerate(nums):
            b = n // (valueDiff + 1)
            if b in buckets:
                return True
            if b - 1 in buckets and abs(n - buckets[b - 1]) <= valueDiff:
                return True
            if b + 1 in buckets and abs(n - buckets[b + 1]) <= valueDiff:
                return True
            buckets[b] = n
            if i >= indexDiff:
                del buckets[nums[i - indexDiff] // (valueDiff + 1)]
        return False
