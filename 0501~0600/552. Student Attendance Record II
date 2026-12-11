class Solution:
    def checkRecord(self, n: int) -> int:
        mod=10**9+7
        a,b,c,d,e,f=1,0,0,0,0,0
        for _ in range(n):
            a,b,c,d,e,f=(a+b+c)%mod,a,b,(a+b+c+d+e+f)%mod,d,e
        return (a+b+c+d+e+f)%mod
