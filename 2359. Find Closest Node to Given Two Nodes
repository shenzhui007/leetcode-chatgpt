from typing import List

class Solution:
    def closestMeetingNode(self, edges: List[int], node1: int, node2: int) -> int:
        def distances(start):
            result = [-1] * len(edges)
            distance = 0
            while start != -1 and result[start] == -1:
                result[start] = distance
                start = edges[start]
                distance += 1
            return result

        first, second = distances(node1), distances(node2)
        best_distance = len(edges)
        answer = -1
        for node, (a, b) in enumerate(zip(first, second)):
            if a >= 0 and b >= 0 and max(a, b) < best_distance:
                best_distance = max(a, b)
                answer = node
        return answer
