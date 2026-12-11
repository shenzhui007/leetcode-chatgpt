from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab,ac,bc=lcm(a,b),lcm(a,c),lcm(b,c)
        abc=lcm(ab,c)
        lo,hi=1,n*min(a,b,c)
        while lo<hi:
            mid=(lo+hi)//2
            count=mid//a+mid//b+mid//c-mid//ab-mid//ac-mid//bc+mid//abc
            if count>=n:
                hi=mid
            else:
                lo=mid+1
        return lo
