from typing import List

class Solution:
    def maximumScore(self, scores: List[int], edges: List[List[int]]) -> int:
        neighbors = [[] for _ in scores]
        for first, second in edges:
            for node, neighbor in ((first, second), (second, first)):
                best = neighbors[node]
                best.append(neighbor)
                best.sort(key=scores.__getitem__, reverse=True)
                if len(best) > 3:
                    best.pop()

        answer = -1
        for first, second in edges:
            middle = scores[first] + scores[second]
            for left in neighbors[first]:
                if left == second:
                    continue
                for right in neighbors[second]:
                    if right != first and right != left:
                        answer = max(answer, middle + scores[left] + scores[right])
        return answer
