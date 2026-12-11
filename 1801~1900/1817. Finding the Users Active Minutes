from collections import defaultdict
from typing import List

class Solution:
    def findingUsersActiveMinutes(self, logs: List[List[int]], k: int) -> List[int]:
        minutes = defaultdict(set)
        for user, minute in logs:
            minutes[user].add(minute)
        result = [0] * k
        for active in minutes.values():
            result[len(active) - 1] += 1
        return result
