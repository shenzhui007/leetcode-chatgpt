from typing import List


class Solution:
    def checkStraightLine(self, coordinates: List[List[int]]) -> bool:
        x,y=coordinates[0]
        dx,dy=coordinates[1][0]-x,coordinates[1][1]-y
        return all((a-x)*dy==(b-y)*dx for a,b in coordinates)
