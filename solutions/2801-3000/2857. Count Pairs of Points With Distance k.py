from typing import List


class Solution:
    def countPairs(self, coordinates: List[List[int]], k: int) -> int:
        seen = {}
        answer = 0
        for x, y in coordinates:
            for dx in range(k + 1):
                answer += seen.get((x ^ dx, y ^ (k - dx)), 0)
            seen[x, y] = seen.get((x, y), 0) + 1
        return answer
