from typing import List


class Solution:
    def isBoomerang(self, points: List[List[int]]) -> bool:
        (a,b), (c,d), (e,f) = points
        return (c-a)*(f-b) != (d-b)*(e-a)
