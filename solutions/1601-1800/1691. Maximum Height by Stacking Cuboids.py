from typing import List

class Solution:
    def maxHeight(self, cuboids: List[List[int]]) -> int:
        ordered = sorted(sorted(cuboid) for cuboid in cuboids)
        height = []
        for i, (x, y, z) in enumerate(ordered):
            above = max((height[j] for j in range(i)
                         if ordered[j][0] <= x and ordered[j][1] <= y and ordered[j][2] <= z),
                        default=0)
            height.append(above + z)
        return max(height)
