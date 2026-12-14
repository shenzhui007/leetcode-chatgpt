from typing import List


class Solution:
    def longestSubsequence(self, arr: List[int], difference: int) -> int:
        best={}
        for value in arr:
            best[value]=best.get(value-difference,0)+1
        return max(best.values())
