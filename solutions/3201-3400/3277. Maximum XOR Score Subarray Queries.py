from typing import List


class Solution:
    def maximumSubarrayXor(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        by_left = [[] for _ in nums]
        for i, (a, b) in enumerate(queries):
            by_left[a].append((b, i))
        result = [0] * len(queries)
        score = nums.copy()
        best = nums.copy()
        for a in range(n - 1, -1, -1):
            for b in range(a + 1, n):
                score[b] ^= score[b - 1]
                best[b] = max(best[b], best[b - 1], score[b])
            for b, i in by_left[a]:
                result[i] = best[b]
        return result
