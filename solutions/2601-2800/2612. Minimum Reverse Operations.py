from collections import deque
from typing import List


class Solution:
    def minReverseOperations(self, n: int, p: int, banned: List[int], k: int) -> List[int]:
        # Jump to the next available index of the same parity.
        link = list(range(n + 2))
        for i in banned:
            link[i] = i + 2
        link[p] = p + 2

        def find(i):
            while link[i] != i:
                link[i] = link[link[i]]
                i = link[i]
            return i

        dist = [-1] * n
        dist[p] = 0
        queue = deque([p])
        while queue:
            i = queue.popleft()
            # A reversal starting at a sends i to 2*a + k - 1 - i.
            lo = 2 * max(0, i - k + 1) + k - 1 - i
            hi = 2 * min(i, n - k) + k - 1 - i
            j = find(lo)
            while j <= hi:
                dist[j] = dist[i] + 1
                queue.append(j)
                link[j] = find(j + 2)
                j = link[j]
        return dist
