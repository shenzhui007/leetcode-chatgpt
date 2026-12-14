class Solution:
    def canAliceWin(self, n: int) -> bool:
        for take in range(10, 0, -1):
            if n < take:
                return take % 2 == 1
            n -= take
        return False
