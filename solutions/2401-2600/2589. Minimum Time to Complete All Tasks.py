from typing import List


class Solution:
    def findMinimumTime(self, tasks: List[List[int]]) -> int:
        active = bytearray(1 + max(end for _, end, _ in tasks))
        for start, end, duration in sorted(tasks, key=lambda task: task[1]):
            missing = duration - active.count(1, start, end + 1)
            # The latest free seconds are most useful for later deadlines.
            while missing > 0:
                if not active[end]:
                    active[end] = 1
                    missing -= 1
                end -= 1
        return sum(active)
