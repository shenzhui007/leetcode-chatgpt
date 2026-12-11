from collections import Counter
from typing import List

class Solution:
    def getDistances(self, arr: List[int]) -> List[int]:
        answer = [0] * len(arr)
        counts = Counter()
        index_sums = Counter()
        for i, value in enumerate(arr):
            answer[i] = counts[value] * i - index_sums[value]
            counts[value] += 1
            index_sums[value] += i

        counts.clear()
        index_sums.clear()
        for i in range(len(arr) - 1, -1, -1):
            value = arr[i]
            answer[i] += index_sums[value] - counts[value] * i
            counts[value] += 1
            index_sums[value] += i
        return answer
