class Solution:
    def minFlips(self, target: str) -> int:
        current = '0'
        flips = 0
        for digit in target:
            if digit != current:
                flips += 1
                current = digit
        return flips
