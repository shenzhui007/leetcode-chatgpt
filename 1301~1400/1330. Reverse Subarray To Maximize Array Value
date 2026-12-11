from typing import List


class Solution:
    def maxValueAfterReverse(self, nums: List[int]) -> int:
        total=best=0
        high=float("-inf")
        low=float("inf")
        for i in range(len(nums)-1):
            a,b=nums[i],nums[i+1]
            old=abs(a-b)
            total+=old
            best=max(best,abs(nums[0]-b)-old,abs(nums[-1]-a)-old)
            high=max(high,min(a,b))
            low=min(low,max(a,b))
        return total+max(best,2*(high-low))
