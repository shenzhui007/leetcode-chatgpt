from typing import List


class Solution:
    def lengthAfterTransformations(self, s: str, t: int, nums: List[int]) -> int:
        mod = 1000000007
        matrix = [[int(0 < (j - i) % 26 <= nums[i]) for j in range(26)] for i in range(26)]
        sizes = [1] * 26

        def dot(row, col):
            return sum(a * b for a, b in zip(row, col)) % mod

        while t:
            if t & 1:
                sizes = [dot(row, sizes) for row in matrix]
            t >>= 1
            if t:
                columns = list(zip(*matrix))
                matrix = [[dot(row, col) for col in columns] for row in matrix]
        return sum(sizes[ord(c) - 97] for c in s) % mod
