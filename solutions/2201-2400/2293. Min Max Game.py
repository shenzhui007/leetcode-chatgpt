from typing import List

class Solution:
    def minMaxGame(self, nums: List[int]) -> int:
        while len(nums) > 1:
            next_round = []
            for i in range(0, len(nums), 2):
                combine = min if i % 4 == 0 else max
                next_round.append(combine(nums[i], nums[i + 1]))
            nums = next_round
        return nums[0]
