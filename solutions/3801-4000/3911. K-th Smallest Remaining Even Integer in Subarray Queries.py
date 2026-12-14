from typing import List


class Solution:
    def kthRemainingInteger(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        from bisect import bisect_left
        gaps, pref = [], [0]
        for x in nums:
            if x > 0 and x%2 == 0:
                gaps.append(x//2-1-len(gaps))
            pref.append(len(gaps))
        ans = []
        for l, r, k in queries:
            a = pref[l]
            b = bisect_left(gaps, k-a, a, pref[r+1])
            ans.append(2*(k+b-a))
        return ans
