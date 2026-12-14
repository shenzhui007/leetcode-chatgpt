from typing import List


class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        from heapq import nlargest
        gaps = [x-y for x, y in zip(startTime+[eventTime], [0]+endTime)]
        largest = nlargest(3, range(len(gaps)), key=gaps.__getitem__)
        ans = 0
        for i, (a, b) in enumerate(zip(startTime, endTime)):
            free = gaps[i] + gaps[i+1]
            if any(j not in (i, i+1) and gaps[j] >= b-a for j in largest):
                free += b-a
            ans = max(ans, free)
        return ans
