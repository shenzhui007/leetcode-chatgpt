from typing import List


class Solution:
    def countGroups(self, position: List[int], speed: List[int], distance: int) -> int:
        limit = float("inf")
        groups = 0
        for i in range(len(speed) - 1, -1, -1):
            if i + 1 < len(speed) and position[i + 1] - position[i] <= distance:
                continue
            if speed[i] <= limit:
                groups += 1
                limit = speed[i]
        return groups
