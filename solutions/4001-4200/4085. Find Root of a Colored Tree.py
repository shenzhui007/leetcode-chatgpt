from typing import List


class Solution:
    def findColoredRoot(self, edges: List[List[int]], colors: str) -> int:
        parent = set()
        children = [0] * len(colors)
        after = {"R": "B", "B": "W", "W": "R"}
        for a, b in edges:
            if colors[a] == colors[b]:
                return -1
            if after[colors[a]] != colors[b]:
                a, b = b, a
            children[a] += 1
            if b in parent or children[a] > 2:
                return -1
            parent.add(b)
        return next(i for i in range(len(colors)) if i not in parent)
