from math import lcm

class Solution:
    def minimizeSet(self, divisor1: int, divisor2: int, uniqueCnt1: int, uniqueCnt2: int) -> int:
        common = lcm(divisor1, divisor2)
        total = uniqueCnt1 + uniqueCnt2
        left, right = 1, 2 * total
        while left < right:
            middle = (left + right) // 2
            if (middle - middle // divisor1 >= uniqueCnt1
                    and middle - middle // divisor2 >= uniqueCnt2
                    and middle - middle // common >= total):
                right = middle
            else:
                left = middle + 1
        return left
