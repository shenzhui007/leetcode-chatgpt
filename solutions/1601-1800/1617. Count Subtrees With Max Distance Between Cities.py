from typing import List

class Solution:
    def countSubgraphsForEachDiameter(self, n: int, edges: List[List[int]]) -> List[int]:
        neighbors = [0] * n
        for a, b in edges:
            neighbors[a - 1] |= 1 << (b - 1)
            neighbors[b - 1] |= 1 << (a - 1)

        def farthest(start, chosen):
            frontier = visited = start
            distance = -1
            while frontier:
                last = frontier
                adjacent = 0
                while frontier:
                    bit = frontier & -frontier
                    adjacent |= neighbors[bit.bit_length() - 1]
                    frontier ^= bit
                frontier = adjacent & chosen & ~visited
                visited |= frontier
                distance += 1
            return last & -last, visited, distance

        counts = [0] * (n - 1)
        for chosen in range(1, 1 << n):
            start = chosen & -chosen
            if chosen == start:
                continue
            endpoint, connected, _ = farthest(start, chosen)
            if connected == chosen:
                _, _, diameter = farthest(endpoint, chosen)
                counts[diameter - 1] += 1
        return counts
