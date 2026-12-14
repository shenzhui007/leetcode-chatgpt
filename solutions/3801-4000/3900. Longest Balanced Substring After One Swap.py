class Solution:
    def longestBalanced(self, s: str) -> int:
        from collections import defaultdict, deque
        limit = 2*min(s.count("0"), s.count("1"))
        seen = defaultdict(deque)
        seen[0].append(0)
        ans = balance = 0
        for i, c in enumerate(s, 1):
            balance += 1 if c == "1" else -1
            for d in (balance, balance-2, balance+2):
                q = seen[d]
                while q and i-q[0] > limit:
                    q.popleft()
                if q:
                    ans = max(ans, i-q[0])
            seen[balance].append(i)
        return ans
