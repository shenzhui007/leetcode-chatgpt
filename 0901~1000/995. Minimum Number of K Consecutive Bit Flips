from typing import List


class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        expiry = [0] * (len(nums) + 1)
        active = answer = 0
        for i, value in enumerate(nums):
            active ^= expiry[i]
            if value ^ active == 0:
                if i + k > len(nums):
                    return -1
                active ^= 1
                expiry[i + k] ^= 1
                answer += 1
        return answer
