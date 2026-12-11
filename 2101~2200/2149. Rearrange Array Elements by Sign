from typing import List

class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        answer = [0] * len(nums)
        positive, negative = 0, 1
        for value in nums:
            if value > 0:
                answer[positive] = value
                positive += 2
            else:
                answer[negative] = value
                negative += 2
        return answer
