from typing import List


class Solution:
    def maximumValueSum(self, nums: List[int], k: int, edges: List[List[int]]) -> int:
        # A path toggles only its endpoints, so any even subset is reachable.
        even, odd = nums[0], nums[0] ^ k
        for i in range(1, len(nums)):
            x = nums[i]
            y = x ^ k
            even, odd = max(even + x, odd + y), max(odd + x, even + y)
        return even
