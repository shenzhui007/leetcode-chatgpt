from typing import List

class Solution:
    def maxNumEdgesToRemove(self, n: int, edges: List[List[int]]) -> int:
        shared = list(range(n + 1))

        def find(parent, node):
            while node != parent[node]:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        def join(parent, a, b):
            a, b = find(parent, a), find(parent, b)
            if a == b:
                return False
            parent[a] = b
            return True

        common = 0
        for kind, a, b in edges:
            if kind == 3:
                common += join(shared, a, b)
        alice, bob = shared[:], shared
        a_used = b_used = common
        for kind, a, b in edges:
            if kind == 1:
                a_used += join(alice, a, b)
            elif kind == 2:
                b_used += join(bob, a, b)
        if a_used != n - 1 or b_used != n - 1:
            return -1
        return len(edges) - (a_used + b_used - common)
