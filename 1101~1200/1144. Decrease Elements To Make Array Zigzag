from typing import List


class Solution:
    def movesToMakeZigzag(self, nums: List[int]) -> int:
        cost = [0,0]
        for i,value in enumerate(nums):
            left = nums[i-1] if i else float("inf")
            right = nums[i+1] if i+1<len(nums) else float("inf")
            cost[i%2] += max(0,value-min(left,right)+1)
        return min(cost)
