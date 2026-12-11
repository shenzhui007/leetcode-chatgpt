from typing import List


class Solution:
    def equationsPossible(self, equations: List[str]) -> bool:
        parent = list(range(26))

        def find(x):
            x = ord(x) - ord("a")
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, operator, _, b in equations:
            if operator == "=":
                parent[find(a)] = find(b)
        return all(operator == "=" or find(a) != find(b)
                   for a, operator, _, b in equations)
