from itertools import permutations
from typing import List


class Solution:
    def largestTimeFromDigits(self, arr: List[int]) -> str:
        best = -1
        for a, b, c, d in permutations(arr):
            hour, minute = 10*a + b, 10*c + d
            if hour < 24 and minute < 60:
                best = max(best, hour * 60 + minute)
        if best < 0:
            return ""
        hour, minute = divmod(best, 60)
        return f"{hour:02d}:{minute:02d}"
