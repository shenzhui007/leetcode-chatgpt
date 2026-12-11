from typing import List

class Solution:
    def maximumDifference(self, nums: List[int]) -> int:
        smallest = nums[0]
        best = -1
        for i in range(1,len(nums)):
            x = nums[i]
            if x > smallest:
                best = max(best,x-smallest)
            smallest = min(smallest,x)
        return best
