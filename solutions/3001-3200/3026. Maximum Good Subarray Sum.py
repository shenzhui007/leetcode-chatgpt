from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        minimum = {}
        prefix = 0
        best = None
        for x in nums:
            minimum[x] = min(minimum.get(x, prefix), prefix)
            prefix += x
            for start in (x - k, x + k):
                if start in minimum:
                    total = prefix - minimum[start]
                    if best is None or total > best:
                        best = total
        return best if best is not None else 0
