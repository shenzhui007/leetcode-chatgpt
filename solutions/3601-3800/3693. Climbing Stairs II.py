from typing import List


class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        a = b = float("inf")
        c = 0
        for x in costs:
            a, b, c = b, c, x+min(a+9, b+4, c+1)
        return c
