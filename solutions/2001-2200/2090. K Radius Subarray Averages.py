from typing import List

class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        width = 2 * k + 1
        answer = [-1] * len(nums)
        window = 0
        for i, value in enumerate(nums):
            window += value
            if i >= width:
                window -= nums[i - width]
            if i >= width - 1:
                answer[i - k] = window // width
        return answer
