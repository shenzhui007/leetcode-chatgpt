from typing import List


class Solution:
    def minDominoRotations(self, tops: List[int], bottoms: List[int]) -> int:
        best = len(tops) + 1
        for target in {tops[0], bottoms[0]}:
            top = bottom = 0
            for a, b in zip(tops, bottoms):
                if target != a and target != b:
                    break
                top += a != target
                bottom += b != target
            else:
                best = min(best, top, bottom)
        return best if best <= len(tops) else -1
