from typing import List


class Solution:
    def aggregateTimeSeries(self, series1: List[List[int]], series2: List[List[int]]) -> List[List[int]]:
        i = j = 0
        ans = []
        while i < len(series1) and j < len(series2):
            a, x = series1[i]
            b, y = series2[j]
            ans.append([min(a, b), x+y])
            i += a <= b
            j += b <= a
        return ans+series1[i:]+series2[j:]
