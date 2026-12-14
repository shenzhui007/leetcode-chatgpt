class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        side = 2*k+1
        return ((n-1)//side+1)*((m-1)//side+1)
