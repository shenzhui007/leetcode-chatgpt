from typing import List


class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        end=-1
        result=0
        for a,b in sorted(intervals,key=lambda x:(x[0],-x[1])):
            if b>end:
                result+=1
                end=b
        return result
