from typing import List


class Solution:
    def shortestDistanceAfterQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        nxt = list(range(1, n + 1))
        length = n - 1
        answer = []
        for a, b in queries:
            if 0 < nxt[a] < b:
                i = nxt[a]
                while i < b:
                    nxt[i], i = 0, nxt[i]
                    length -= 1
                nxt[a] = b
            answer.append(length)
        return answer
