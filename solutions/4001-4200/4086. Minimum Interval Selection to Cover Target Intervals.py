from typing import List


class Solution:
    def minSelection(self, availableIntervals: List[List[int]], targetIntervals: List[List[int]]) -> int:
        intervals = sorted(availableIntervals)
        reach = float("-inf")
        i = ans = 0
        for a, b in sorted(targetIntervals):
            while reach < b:
                start = max(a, reach)
                far = reach
                while i < len(intervals) and intervals[i][0] <= start:
                    far = max(far, intervals[i][1])
                    i += 1
                if far < start or far == reach:
                    return -1
                reach = far
                ans += 1
        return ans
