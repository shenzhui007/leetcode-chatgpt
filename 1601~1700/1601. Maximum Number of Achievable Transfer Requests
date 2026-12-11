from itertools import combinations
from typing import List

class Solution:
    def maximumRequests(self, n: int, requests: List[List[int]]) -> int:
        for size in range(len(requests), 0, -1):
            for selected in combinations(requests, size):
                balance = [0] * n
                for source, destination in selected:
                    balance[source] -= 1
                    balance[destination] += 1
                if not any(balance):
                    return size
        return 0
