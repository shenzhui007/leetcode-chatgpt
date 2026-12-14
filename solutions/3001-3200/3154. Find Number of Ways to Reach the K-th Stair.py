from math import comb


class Solution:
    def waysToReachStair(self, k: int) -> int:
        jumps = total = 0
        while True:
            down = (1 << jumps) - k
            if down > jumps + 1:
                return total
            if down >= 0:
                # Choose the gaps before, between and after jumps that contain a down step.
                total += comb(jumps + 1, down)
            jumps += 1
