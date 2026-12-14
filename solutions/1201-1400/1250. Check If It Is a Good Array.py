from math import gcd
from typing import List


class Solution:
    def isGoodArray(self, nums: List[int]) -> bool:
        g=0
        for value in nums:
            g=gcd(g,value)
            if g==1:
                return True
        return False
