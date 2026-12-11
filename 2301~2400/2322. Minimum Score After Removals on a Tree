from typing import List

class Solution:
    def minimumScore(self, nums: List[int], edges: List[List[int]]) -> int:
        size = len(nums)
        graph = [[] for _ in nums]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        parent = [-1] * size
        order = []
        stack = [0]
        while stack:
            node = stack.pop()
            order.append(node)
            for child in graph[node]:
                if child != parent[node]:
                    parent[child] = node
                    stack.append(child)

        subtree = nums[:]
        length = [1] * size
        for node in reversed(order[1:]):
            ancestor = parent[node]
            subtree[ancestor] ^= subtree[node]
            length[ancestor] += length[node]

        total = subtree[0]
        best = float('inf')
        for i in range(1, size):
            first = order[i]
            xor_first = subtree[first]
            end = i + length[first]
            for j in range(i + 1, size):
                xor_second = subtree[order[j]]
                if j < end:
                    a, b, c = xor_first ^ xor_second, xor_second, total ^ xor_first
                else:
                    a, b, c = xor_first, xor_second, total ^ xor_first ^ xor_second
                best = min(best, max(a, b, c) - min(a, b, c))
                if best == 0:
                    return 0
        return best
