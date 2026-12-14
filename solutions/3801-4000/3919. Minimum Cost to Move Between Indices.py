from typing import List


class Solution:
    def minCost(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        from itertools import pairwise
        gaps = [float("inf")]+[b-a for a, b in pairwise(nums)]+[float("inf")]
        right, left = [0], [0]
        for i in range(1, len(nums)):
            d = gaps[i]
            right.append(right[-1]+(1 if d < gaps[i-1] else d))
            left.append(left[-1]+(1 if d <= gaps[i+1] else d))
        return [right[b]-right[a] if a < b else left[a]-left[b] for a, b in queries]
