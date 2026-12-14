from typing import List


class Solution:
    def countTasks(self, tasks: List[int], shifts: List[int]) -> List[int]:
        from bisect import bisect_right
        from itertools import accumulate
        ends = list(accumulate(tasks))
        elapsed = 0
        ans = []
        drelvanito = shifts
        for duration in drelvanito:
            elapsed += duration
            ans.append(len(tasks) - bisect_right(ends, elapsed))
            if elapsed >= ends[-1]:
                elapsed = 0
        return ans
