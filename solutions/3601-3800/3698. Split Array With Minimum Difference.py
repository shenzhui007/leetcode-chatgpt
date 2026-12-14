from typing import List


class Solution:
    def splitArray(self, nums: List[int]) -> int:
        j = len(nums)-1
        while j and nums[j-1] > nums[j]:
            j -= 1
        total = sum(nums)
        left = 0
        ans = total+1
        for i in range(len(nums)-1):
            if i and nums[i-1] >= nums[i]:
                break
            left += nums[i]
            if i+1 >= j:
                ans = min(ans, abs(2*left-total))
        return ans if ans <= total else -1
