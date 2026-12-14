from typing import List


class Solution:
    def internalAngles(self, sides: List[int]) -> List[float]:
        from math import acos, degrees
        a, b, c = sorted(sides)
        if a+b <= c:
            return []
        return [degrees(acos((y*y+z*z-x*x)/(2*y*z))) for x, y, z in ((a,b,c), (b,c,a), (c,a,b))]
