from typing import List

class Solution:
    def countHillValley(self, nums: List[int]) -> int:
        previous_direction = 0
        answer = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            direction = 1 if nums[i] > nums[i - 1] else -1
            if previous_direction and direction != previous_direction:
                answer += 1
            previous_direction = direction
        return answer
