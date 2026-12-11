from typing import List

class Solution:
    def sumOfBeauties(self, nums: List[int]) -> int:
        n = len(nums)
        suffix = nums[:]
        for i in range(n-2,-1,-1):
            suffix[i] = min(suffix[i],suffix[i+1])
        prefix = nums[0]
        answer = 0
        for i in range(1,n-1):
            if prefix < nums[i] < suffix[i+1]:
                answer += 2
            elif nums[i-1] < nums[i] < nums[i+1]:
                answer += 1
            prefix = max(prefix,nums[i])
        return answer
