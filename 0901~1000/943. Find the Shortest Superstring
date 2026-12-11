from typing import List


class Solution:
    def shortestSuperstring(self, words: List[str]) -> str:
        n = len(words)
        overlap = [[0] * n for _ in range(n)]
        for i, a in enumerate(words):
            for j, b in enumerate(words):
                if i == j:
                    continue
                for length in range(min(len(a), len(b)), 0, -1):
                    if a.endswith(b[:length]):
                        overlap[i][j] = length
                        break

        full = (1 << n) - 1
        dp = [[-1] * n for _ in range(full + 1)]
        parent = [[-1] * n for _ in range(full + 1)]
        for i in range(n):
            dp[1 << i][i] = 0
        for mask in range(1, full + 1):
            for i in range(n):
                if dp[mask][i] < 0:
                    continue
                for j in range(n):
                    if mask & (1 << j):
                        continue
                    nxt = mask | (1 << j)
                    score = dp[mask][i] + overlap[i][j]
                    if score > dp[nxt][j]:
                        dp[nxt][j] = score
                        parent[nxt][j] = i

        last = max(range(n), key=lambda i: dp[full][i])
        path = []
        mask = full
        while last != -1:
            path.append(last)
            previous = parent[mask][last]
            mask ^= 1 << last
            last = previous
        path.reverse()
        parts = [words[path[0]]]
        for i, j in zip(path, path[1:]):
            parts.append(words[j][overlap[i][j]:])
        return "".join(parts)
