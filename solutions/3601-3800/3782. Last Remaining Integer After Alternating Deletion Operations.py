class Solution:
    def lastInteger(self, n: int) -> int:
        first = step = 1
        right = False
        while n > 1:
            if right and n%2 == 0:
                first += step
            n = (n+1)//2
            step *= 2
            right = not right
        return first
