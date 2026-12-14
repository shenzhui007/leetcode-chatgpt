from typing import List


class Solution:
    def maximumSumSubsequence(self, nums: List[int], queries: List[List[int]]) -> int:
        # Each pair of flags says whether the outer left and right ends may be used.
        def merge(left, right):
            a00, a01, a10, a11 = left
            b00, b01, b10, b11 = right
            # Forbid at least one of the two adjacent inner ends.
            return (max(a00 + b10, a01 + b00),
                    max(a00 + b11, a01 + b01),
                    max(a10 + b10, a11 + b00),
                    max(a10 + b11, a11 + b01))

        size = 1 << (len(nums) - 1).bit_length()
        tree = [(0, 0, 0, 0)] * (2 * size)
        for i, x in enumerate(nums):
            tree[size + i] = (0, 0, 0, max(0, x))
        for i in range(size - 1, 0, -1):
            tree[i] = merge(tree[2 * i], tree[2 * i + 1])

        total = 0
        for pos, value in queries:
            i = size + pos
            tree[i] = (0, 0, 0, max(0, value))
            while i > 1:
                i //= 2
                tree[i] = merge(tree[2 * i], tree[2 * i + 1])
            total += tree[1][3]
        return total % (10**9 + 7)
