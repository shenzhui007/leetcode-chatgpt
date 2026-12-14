from typing import List


class Solution:
    def minimumCost(self, start: List[int], target: List[int],
                    specialRoads: List[List[int]]) -> int:
        def walk(x, y, a, b):
            return abs(x - a) + abs(y - b)

        best = walk(*start, *target)
        # Each state ends immediately after taking a particular special road.
        pending = {i: walk(*start, x, y) + cost
                   for i, (x, y, _, _, cost) in enumerate(specialRoads)}
        while pending:
            i = min(pending, key=pending.get)
            dist = pending.pop(i)
            if dist >= best:
                break
            _, _, x, y, _ = specialRoads[i]
            best = min(best, dist + walk(x, y, *target))
            for j in pending:
                a, b, _, _, cost = specialRoads[j]
                pending[j] = min(pending[j], dist + walk(x, y, a, b) + cost)
        return best
