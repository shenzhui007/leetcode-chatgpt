from math import comb
from typing import List

class Solution:
    def kthSmallestPath(self, destination: List[int], k: int) -> str:
        vertical, horizontal = destination
        path = []
        while horizontal and vertical:
            starts_horizontal = comb(horizontal + vertical - 1, vertical)
            if k <= starts_horizontal:
                path.append('H')
                horizontal -= 1
            else:
                path.append('V')
                vertical -= 1
                k -= starts_horizontal
        return ''.join(path) + 'H' * horizontal + 'V' * vertical
