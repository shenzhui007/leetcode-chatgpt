from typing import List


class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        ordered = sorted(points, key=lambda p: (p[0], -p[1]))
        result = 0
        for i, (_, top) in enumerate(ordered):
            highest = float("-inf")
            for j in range(i + 1, len(ordered)):
                bottom = ordered[j][1]
                if highest < bottom <= top:
                    result += 1
                    highest = bottom
                    if highest == top:
                        break
        return result
