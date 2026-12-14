from collections import Counter
from heapq import heappop, heappush
from typing import List


class Solution:
    def mostFrequentIDs(self, nums: List[int], freq: List[int]) -> List[int]:
        counts = Counter()
        heap = []
        answer = []
        for x, delta in zip(nums, freq):
            counts[x] += delta
            heappush(heap, (-counts[x], x))
            while -heap[0][0] != counts[heap[0][1]]:
                heappop(heap)
            answer.append(-heap[0][0])
        return answer
