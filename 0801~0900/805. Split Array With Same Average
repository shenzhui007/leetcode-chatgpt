from typing import List


class Solution:
    def splitArraySameAverage(self, nums: List[int]) -> bool:
        n, total = len(nums), sum(nums)
        # A valid partition has a smaller side of size at most n // 2.
        candidates = [k for k in range(1, n // 2 + 1) if total * k % n == 0]
        if not candidates:
            return False

        # Bit s of possible[k] says whether k elements can sum to s.
        limit = max(candidates)
        possible = [1] + [0] * limit
        for i, num in enumerate(nums, 1):
            for k in range(min(i, limit), 0, -1):
                possible[k] |= possible[k - 1] << num
        return any((possible[k] >> (total * k // n)) & 1 for k in candidates)
