from typing import List

class Solution:
    def sortEvenOdd(self, nums: List[int]) -> List[int]:
        answer = nums[:]
        answer[::2] = sorted(nums[::2])
        answer[1::2] = sorted(nums[1::2], reverse=True)
        return answer
