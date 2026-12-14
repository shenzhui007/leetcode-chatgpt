class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        return sum(d*(d-1) for d in map(int, str(n))) >= 50
