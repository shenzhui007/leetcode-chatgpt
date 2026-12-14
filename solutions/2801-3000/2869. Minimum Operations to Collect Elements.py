from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        needed = set(range(1, k + 1))
        for steps, value in enumerate(reversed(nums), 1):
            needed.discard(value)
            if not needed:
                return steps
        return -1
