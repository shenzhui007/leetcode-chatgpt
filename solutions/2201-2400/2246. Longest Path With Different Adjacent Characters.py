from collections import deque
from typing import List

class Solution:
    def longestPath(self, parent: List[int], s: str) -> int:
        size = len(parent)
        children_left = [0] * size
        for i in range(1, size):
            children_left[parent[i]] += 1

        queue = deque(i for i, count in enumerate(children_left) if count == 0)
        longest = [0] * size
        second = [0] * size
        answer = 1
        while queue:
            node = queue.popleft()
            answer = max(answer, 1 + longest[node] + second[node])
            if node == 0:
                continue
            ancestor = parent[node]
            if s[node] != s[ancestor]:
                length = 1 + longest[node]
                if length > longest[ancestor]:
                    second[ancestor] = longest[ancestor]
                    longest[ancestor] = length
                elif length > second[ancestor]:
                    second[ancestor] = length
            children_left[ancestor] -= 1
            if children_left[ancestor] == 0:
                queue.append(ancestor)
        return answer
