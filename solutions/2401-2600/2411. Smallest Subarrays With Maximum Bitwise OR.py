from typing import List

class Solution:
    def smallestSubarrays(self, nums: List[int]) -> List[int]:
        next_position = [-1] * max(nums).bit_length()
        answer = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            bits = nums[i]
            while bits:
                bit = bits & -bits
                next_position[bit.bit_length() - 1] = i
                bits ^= bit
            answer[i] = max(i, max(next_position, default=-1)) - i + 1
        return answer
