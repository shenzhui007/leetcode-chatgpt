from typing import List

class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        target = sum(nums) % p
        if not target:
            return 0

        latest = {0: -1}
        remainder = 0
        shortest = len(nums)
        for index, value in enumerate(nums):
            remainder = (remainder + value) % p
            start = latest.get((remainder - target) % p)
            if start is not None:
                shortest = min(shortest, index - start)
            latest[remainder] = index
        return shortest if shortest < len(nums) else -1
