from typing import List


class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        result = 0
        for left, top in points:
            for right, bottom in points:
                if left <= right and bottom <= top:
                    inside = sum(left <= x <= right and bottom <= y <= top
                                 for x, y in points)
                    if inside == 2:
                        result += 1
        return result
