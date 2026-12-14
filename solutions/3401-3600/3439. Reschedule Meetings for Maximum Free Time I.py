from typing import List


class Solution:
    def maxFreeTime(self, eventTime: int, k: int, startTime: List[int], endTime: List[int]) -> int:
        gaps = [x-y for x, y in zip(startTime+[eventTime], [0]+endTime)]
        best = window = sum(gaps[:k+1])
        for i in range(k+1, len(gaps)):
            window += gaps[i] - gaps[i-k-1]
            best = max(best, window)
        return best
