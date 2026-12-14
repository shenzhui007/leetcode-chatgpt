from typing import List


class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        free = end = 0
        for start, finish in sorted(meetings):
            free += max(0, start - end - 1)
            end = max(end, finish)
        return free + days - end
