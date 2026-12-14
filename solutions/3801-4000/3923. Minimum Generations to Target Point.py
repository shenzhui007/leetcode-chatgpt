from typing import List


class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        seen = set(map(tuple, points))
        front = seen.copy()
        goal = tuple(target)
        depth = 0
        while front:
            if goal in front:
                return depth
            nxt = set()
            for x, y, z in front:
                for a, b, c in seen:
                    nxt.add(((x+a)//2, (y+b)//2, (z+c)//2))
            front = nxt-seen
            seen.update(front)
            depth += 1
        return -1
