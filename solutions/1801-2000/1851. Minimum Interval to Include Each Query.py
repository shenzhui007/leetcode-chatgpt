from heapq import heappop, heappush
from typing import List

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals = sorted(intervals)
        heap = []
        added = 0
        answers = [-1] * len(queries)
        for query, index in sorted((value, i) for i, value in enumerate(queries)):
            while added < len(intervals) and intervals[added][0] <= query:
                left, right = intervals[added]
                heappush(heap, (right - left + 1, right))
                added += 1
            while heap and heap[0][1] < query:
                heappop(heap)
            if heap:
                answers[index] = heap[0][0]
        return answers
