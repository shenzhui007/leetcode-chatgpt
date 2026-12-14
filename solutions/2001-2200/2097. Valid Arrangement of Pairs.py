from collections import Counter, defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adjacency = defaultdict(list)
        balance = Counter()
        for start, end in pairs:
            adjacency[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        start = next((node for node, degree in balance.items() if degree == 1), pairs[0][0])
        stack = [start]
        reversed_trail = []
        while stack:
            node = stack[-1]
            if adjacency[node]:
                stack.append(adjacency[node].pop())
            else:
                reversed_trail.append(stack.pop())

        trail = reversed_trail[::-1]
        return [[trail[i], trail[i + 1]] for i in range(len(trail) - 1)]
