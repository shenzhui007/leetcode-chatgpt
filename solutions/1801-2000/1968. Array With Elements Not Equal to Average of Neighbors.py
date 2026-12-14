from typing import List

class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        nums.sort()
        answer = []
        n = len(nums)
        mid = (n+1)//2
        for i in range(mid):
            answer.append(nums[i])
            if i+mid < n:
                answer.append(nums[i+mid])
        return answer
