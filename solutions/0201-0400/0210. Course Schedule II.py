from typing import List
from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        in_degree = [0] * numCourses
        for x, y in prerequisites:
            graph[y].append(x)
            in_degree[x] += 1
        
        q = deque(i for i in range(numCourses) if in_degree[i] == 0)
        result = []
        
        while q:
            curr = q.popleft()
            result.append(curr)
            for neighbor in graph[curr]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    q.append(neighbor)
        
        if len(result) != numCourses:
            return []
        else:
            return result
