from typing import List

class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        ordered = sorted((weight, a, b, i) for i, (a, b, weight) in enumerate(edges))

        def mst(skip=-1, force=-1):
            parent = list(range(n))
            size = [1] * n

            def find(node):
                while node != parent[node]:
                    parent[node] = parent[parent[node]]
                    node = parent[node]
                return node

            def join(a, b):
                a, b = find(a), find(b)
                if a == b:
                    return False
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
                return True

            total = used = 0
            if force >= 0:
                a, b, total = edges[force]
                join(a, b)
                used = 1
            for weight, a, b, index in ordered:
                if index != skip and join(a, b):
                    total += weight
                    used += 1
                    if used == n - 1:
                        break
            return total if used == n - 1 else float('inf')

        baseline = mst()
        critical = []
        optional = []
        for i in range(len(edges)):
            if mst(skip=i) > baseline:
                critical.append(i)
            elif mst(force=i) == baseline:
                optional.append(i)
        return [critical, optional]
