from typing import List

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(node):
            while node != parent[node]:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        answer = []
        for first, second in requests:
            root_first, root_second = find(first), find(second)
            if root_first == root_second:
                answer.append(True)
                continue

            allowed = True
            for a, b in restrictions:
                root_a, root_b = find(a), find(b)
                if ((root_a == root_first and root_b == root_second)
                        or (root_a == root_second and root_b == root_first)):
                    allowed = False
                    break

            answer.append(allowed)
            if allowed:
                if size[root_first] < size[root_second]:
                    root_first, root_second = root_second, root_first
                parent[root_second] = root_first
                size[root_first] += size[root_second]
        return answer
