from typing import List


class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        from collections import defaultdict, deque
        kept = defaultdict(deque)
        ans = 0
        for i, x in enumerate(arrivals):
            q = kept[x]
            while q and q[0] <= i-w:
                q.popleft()
            if len(q) == m:
                ans += 1
            else:
                q.append(i)
        return ans
