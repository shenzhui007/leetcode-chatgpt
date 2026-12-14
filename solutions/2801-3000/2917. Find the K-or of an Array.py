from typing import List


class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        answer = 0
        for bit in range(31):
            mask = 1 << bit
            if sum(1 for x in nums if x & mask) >= k:
                answer |= mask
        return answer
