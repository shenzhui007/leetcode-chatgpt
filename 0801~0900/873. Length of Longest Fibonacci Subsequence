from typing import List


class Solution:
    def lenLongestFibSubseq(self, arr: List[int]) -> int:
        index = {value: i for i, value in enumerate(arr)}
        dp = {}
        best = 0
        for k in range(2, len(arr)):
            for j in range(1, k):
                i = index.get(arr[k] - arr[j])
                if i is not None and i < j:
                    length = dp.get((i, j), 2) + 1
                    dp[j, k] = length
                    best = max(best, length)
        return best
