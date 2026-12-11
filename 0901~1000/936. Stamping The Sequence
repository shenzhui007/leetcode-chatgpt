from collections import deque
from typing import List


class Solution:
    def movesToStamp(self, stamp: str, target: str) -> List[int]:
        m, n = len(stamp), len(target)
        waiting = [[] for _ in range(n)]
        missing = [0] * (n - m + 1)
        for start in range(n - m + 1):
            for j, char in enumerate(stamp):
                if target[start + j] != char:
                    missing[start] += 1
                    waiting[start + j].append(start)

        queue = deque(i for i, count in enumerate(missing) if count == 0)
        erased = [False] * n
        count = 0
        order = []
        while queue:
            start = queue.popleft()
            changed = False
            for pos in range(start, start + m):
                if erased[pos]:
                    continue
                erased[pos] = True
                changed = True
                count += 1
                for dependent in waiting[pos]:
                    missing[dependent] -= 1
                    if missing[dependent] == 0:
                        queue.append(dependent)
            if changed:
                order.append(start)
        return order[::-1] if count == n else []
