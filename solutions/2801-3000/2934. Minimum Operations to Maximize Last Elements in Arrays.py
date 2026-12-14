from typing import List


class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)

        def swaps(a, b):
            count = 0
            for i in range(n - 1):
                x, y = nums1[i], nums2[i]
                if x <= a and y <= b:
                    continue
                if y > a or x > b:
                    return n + 1
                count += 1
            return count

        a, b = nums1[-1], nums2[-1]
        best = min(swaps(a, b), 1 + swaps(b, a))
        return best if best <= n else -1
