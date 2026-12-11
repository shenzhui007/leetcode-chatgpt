from typing import List

class Solution:
    def minimalKSum(self, nums: List[int], k: int) -> int:
        start = 1
        total = 0
        for blocked in sorted(set(nums)):
            count = min(k, blocked - start)
            total += count * (2 * start + count - 1) // 2
            k -= count
            if not k:
                return total
            start = blocked + 1
        return total + k * (2 * start + k - 1) // 2
