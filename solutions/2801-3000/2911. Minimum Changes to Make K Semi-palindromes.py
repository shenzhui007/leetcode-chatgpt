class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)
        # Prefix mismatch counts for all pairs of positions a fixed distance apart.
        diff = [[0] * (n + 1) for _ in range(n)]
        for gap in range(1, n):
            row = diff[gap]
            for i in range(n - gap):
                row[i + 1] = row[i] + (s[i] != s[i + gap])

        cost = [[n] * (n + 1) for _ in range(n)]
        for width in range(1, n // 2 + 1):
            # Match the first and last blocks, then reuse the inner blocks' cost.
            inner = previous = [0] * (n + 1)
            for length in range(2 * width, n + 1, width):
                row = diff[length - width]
                current = []
                for i in range(n - length + 1):
                    changes = inner[i + width] + row[i + width] - row[i]
                    current.append(changes)
                    cost[i][i + length] = min(cost[i][i + length], changes)
                inner, previous = previous, current

        dp = [0] + [n] * n
        for parts in range(1, k + 1):
            nxt = [n] * (n + 1)
            for end in range(2 * parts, n - 2 * (k - parts) + 1):
                nxt[end] = min(dp[i] + cost[i][end] for i in range(2 * parts - 2, end - 1))
            dp = nxt
        return dp[n]
