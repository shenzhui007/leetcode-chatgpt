from collections import deque
from typing import List


class Solution:
    def isEscapePossible(self, blocked: List[List[int]], source: List[int], target: List[int]) -> bool:
        walls = set(map(tuple, blocked))
        bound = len(walls) * (len(walls)-1) // 2

        def escapes(start, goal):
            seen = {start}
            queue = deque([start])
            while queue and len(seen) <= bound:
                x, y = queue.popleft()
                if (x, y) == goal:
                    return True
                for dx, dy in ((1,0), (-1,0), (0,1), (0,-1)):
                    p = x+dx, y+dy
                    if (0 <= p[0] < 10**6 and 0 <= p[1] < 10**6
                            and p not in walls and p not in seen):
                        seen.add(p)
                        queue.append(p)
            return len(seen) > bound

        return escapes(tuple(source), tuple(target)) and escapes(tuple(target), tuple(source))
