from typing import List


class Solution:
    def elevatorRequests(self, n: int, requests: List[int]) -> int:
        return sum(abs(x - y) for x, y in zip([0] + requests, requests))
