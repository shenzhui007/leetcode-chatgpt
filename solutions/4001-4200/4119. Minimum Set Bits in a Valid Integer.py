from typing import List


class Solution:
    def minSetBits(self, nums: List[int], k: int) -> int:
        width = max(nums).bit_length()
        limit = 1 << width
        bad = bytearray(limit)
        left = nums.copy()
        right = nums.copy()
        n = len(nums)
        for i in range(1, n):
            if i % k:
                left[i] &= left[i - 1]
            j = n - 1 - i
            if (j + 1) % k:
                right[j] &= right[j + 1]
        for i in range(n - k + 1):
            bad[right[i] & left[i + k - 1]] = 1
        if bad[0]:
            return -1
        for b in range(width):
            step = 1 << b
            for mask in range(limit):
                if mask & step and bad[mask ^ step]:
                    bad[mask] = 1
        return width - max(i.bit_count() for i in range(limit) if not bad[i])
