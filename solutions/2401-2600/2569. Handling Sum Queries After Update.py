from typing import List


class Solution:
    def handleQuery(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        # Map index i to bit i. Only the sum of nums2 is ever observed.
        bits = int("".join(map(str, reversed(nums1))), 2)
        total = sum(nums2)
        result = []
        for kind, a, b in queries:
            if kind == 1:
                bits ^= ((1 << (b - a + 1)) - 1) << a
            elif kind == 2:
                total += a * bits.bit_count()
            else:
                result.append(total)
        return result
