from typing import List


class Solution:
    def minimumOR(self, grid: List[List[int]]) -> int:
        bits = max(map(max, grid)).bit_length()
        ans = (1 << bits)-1
        for j in reversed(range(bits)):
            mask = ans ^ (1 << j)
            if all(any(x & mask == x for x in row) for row in grid):
                ans = mask
        return ans
