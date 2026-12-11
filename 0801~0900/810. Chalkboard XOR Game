from typing import List


class Solution:
    def xorGame(self, nums: List[int]) -> bool:
        # For nonzero XOR, an even number of elements always has a safe move
        # to an odd state. An odd nonzero state cannot force a win.
        xor = 0
        for num in nums:
            xor ^= num
        return xor == 0 or len(nums) % 2 == 0
