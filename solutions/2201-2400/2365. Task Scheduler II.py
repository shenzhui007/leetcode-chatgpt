from typing import List

class Solution:
    def taskSchedulerII(self, tasks: List[int], space: int) -> int:
        next_allowed = {}
        day = 0
        for task in tasks:
            day = max(day + 1, next_allowed.get(task, 1))
            next_allowed[task] = day + space + 1
        return day
