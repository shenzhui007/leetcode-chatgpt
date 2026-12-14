from typing import List


class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        colors = [0] * (n + 2)
        pairs = 0
        answer = []
        for index, color in queries:
            i = index + 1
            old = colors[i]
            for neighbor in (colors[i - 1], colors[i + 1]):
                if neighbor:
                    pairs -= neighbor == old
                    pairs += neighbor == color
            colors[i] = color
            answer.append(pairs)
        return answer
