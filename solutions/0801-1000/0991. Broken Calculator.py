class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        moves = 0
        while target > startValue:
            if target % 2:
                target += 1
            else:
                target //= 2
            moves += 1
        return moves + startValue - target
