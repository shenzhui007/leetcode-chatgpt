from typing import List


class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        # The best score difference for [left, right] uses the two shorter intervals.
        advantage = nums.copy()
        for left in range(len(nums) - 2, -1, -1):
            for right in range(left + 1, len(nums)):
                take_left = nums[left] - advantage[right]
                take_right = nums[right] - advantage[right - 1]
                advantage[right] = max(take_left, take_right)
        return advantage[-1] >= 0

    # Previous versions of the judge used an uppercase initial.
    PredictTheWinner = predictTheWinner
