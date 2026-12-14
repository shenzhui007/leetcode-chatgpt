from typing import List


class Solution:
    def stringIndices(self, wordsContainer: List[str], wordsQuery: List[str]) -> List[int]:
        edges = {}
        best = [0]
        for i, word in enumerate(wordsContainer):
            node = 0
            if len(word) < len(wordsContainer[best[0]]):
                best[0] = i
            for ch in reversed(word):
                key = (node, ch)
                if key not in edges:
                    edges[key] = len(best)
                    best.append(i)
                node = edges[key]
                # Insertion order already favors the earliest equal-length word.
                if len(word) < len(wordsContainer[best[node]]):
                    best[node] = i

        answer = []
        for word in wordsQuery:
            node = 0
            for ch in reversed(word):
                nxt = edges.get((node, ch))
                if nxt is None:
                    break
                node = nxt
            answer.append(best[node])
        return answer
