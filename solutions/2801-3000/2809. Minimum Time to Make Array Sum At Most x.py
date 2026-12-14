from typing import List


class Solution:
    def minimumTime(self, nums1: List[int], nums2: List[int], x: int) -> int:
        initial, growth = sum(nums1), sum(nums2)
        if initial <= x:
            return 0

        # Reset faster-growing elements later to remove more of their growth.
        saved = [0] * (len(nums1) + 1)
        for i, (rate, value) in enumerate(sorted(zip(nums2, nums1)), 1):
            for t in range(i, 0, -1):
                saved[t] = max(saved[t], saved[t - 1] + value + t * rate)

        for t, reduction in enumerate(saved):
            if initial + t * growth - reduction <= x:
                return t
        return -1
