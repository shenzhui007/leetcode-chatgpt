from collections import deque
from typing import List

class Solution:
    def isPrintable(self, targetGrid: List[List[int]]) -> bool:
        bounds = {}
        for r, row in enumerate(targetGrid):
            for c, color in enumerate(row):
                top, bottom, left, right = bounds.get(color, (r, r, c, c))
                bounds[color] = (min(top, r), max(bottom, r), min(left, c), max(right, c))

        following = {color: set() for color in bounds}
        incoming = dict.fromkeys(bounds, 0)
        for color, (top, bottom, left, right) in bounds.items():
            for r in range(top, bottom + 1):
                for c in range(left, right + 1):
                    other = targetGrid[r][c]
                    if other != color and other not in following[color]:
                        following[color].add(other)
                        incoming[other] += 1

        queue = deque(color for color, count in incoming.items() if count == 0)
        printed = 0
        while queue:
            color = queue.popleft()
            printed += 1
            for other in following[color]:
                incoming[other] -= 1
                if incoming[other] == 0:
                    queue.append(other)
        return printed == len(bounds)
