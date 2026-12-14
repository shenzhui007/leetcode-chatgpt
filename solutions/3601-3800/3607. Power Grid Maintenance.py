from typing import List


class Solution:
    def processQueries(self, c: int, connections: List[List[int]], queries: List[List[int]]) -> List[int]:
        parent = list(range(c+1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in connections:
            parent[find(u)] = find(v)
        groups = [[] for _ in parent]
        for x in range(c, 0, -1):
            groups[find(x)].append(x)
        off = set()
        ans = []
        for op, x in queries:
            if op == 2:
                off.add(x)
            elif x not in off:
                ans.append(x)
            else:
                group = groups[find(x)]
                while group and group[-1] in off:
                    group.pop()
                ans.append(group[-1] if group else -1)
        return ans
