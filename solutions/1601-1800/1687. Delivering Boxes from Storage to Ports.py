from collections import deque
from typing import List

class Solution:
    def boxDelivering(self, boxes: List[List[int]], portsCount: int,
                      maxBoxes: int, maxWeight: int) -> int:
        n = len(boxes)
        weights = [0] * (n + 1)
        changes = [0] * n
        for i, (port, weight) in enumerate(boxes):
            weights[i + 1] = weights[i] + weight
            if i:
                changes[i] = changes[i - 1] + (port != boxes[i - 1][0])

        candidates = deque([(0, 0)])
        trips = 0
        for end in range(1, n + 1):
            while end - candidates[0][0] > maxBoxes or weights[end] - weights[candidates[0][0]] > maxWeight:
                candidates.popleft()
            trips = 2 + changes[end - 1] + candidates[0][1]
            if end < n:
                score = trips - changes[end]
                while candidates and candidates[-1][1] >= score:
                    candidates.pop()
                candidates.append((end, score))
        return trips
