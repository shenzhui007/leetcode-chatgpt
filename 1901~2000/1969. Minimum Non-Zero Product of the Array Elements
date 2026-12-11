class Solution:
    def minNonZeroProduct(self, p: int) -> int:
        mod = 10**9+7
        maximum = (1<<p)-1
        return maximum*pow(maximum-1,maximum//2,mod)%mod
