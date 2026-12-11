from collections import deque
from typing import List

class Solution:
    def waysToBuildRooms(self, prevRoom: List[int]) -> int:
        mod = 10**9 + 7
        n = len(prevRoom)
        remaining = [0] * n
        for parent in prevRoom[1:]:
            remaining[parent] += 1
        sizes = [1] * n
        queue = deque(i for i in range(1,n) if remaining[i] == 0)
        denominator = 1
        while queue:
            node = queue.popleft()
            denominator = denominator * sizes[node] % mod
            parent = prevRoom[node]
            sizes[parent] += sizes[node]
            remaining[parent] -= 1
            if parent != 0 and remaining[parent] == 0:
                queue.append(parent)
        factorial = 1
        for i in range(1,n):
            factorial = factorial * i % mod
        return factorial * pow(denominator, mod - 2, mod) % mod
