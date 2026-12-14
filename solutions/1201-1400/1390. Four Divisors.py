from typing import List
from math import isqrt

class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        ans=0
        for x in nums:
            count=total=0
            for i in range(1,isqrt(x)+1):
                if x%i==0:
                    j=x//i
                    count+=1 if i==j else 2
                    total+=i if i==j else i+j
                    if count>4:
                        break
            if count==4:
                ans+=total
        return ans
