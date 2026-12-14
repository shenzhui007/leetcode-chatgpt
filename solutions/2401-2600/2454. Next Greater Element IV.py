from typing import List

class Solution:
    def secondGreaterElement(self, nums: List[int]) -> List[int]:
        first = []
        second = []
        answer = [-1] * len(nums)
        for i, value in enumerate(nums):
            while second and nums[second[-1]] < value:
                answer[second.pop()] = value
            promoted = []
            while first and nums[first[-1]] < value:
                promoted.append(first.pop())
            second.extend(reversed(promoted))
            first.append(i)
        return answer
