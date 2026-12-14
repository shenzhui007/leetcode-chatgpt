from typing import List


class Solution:
    def countStableSubarrays(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        end = [n]*n
        suffix = [0]*(n+1)
        for i in range(n-1, -1, -1):
            if i+1 < n:
                end[i] = end[i+1] if nums[i] <= nums[i+1] else i+1
            suffix[i] = suffix[i+1]+end[i]-i
        begin = [0]*n
        for i in range(1, n):
            begin[i] = begin[i-1] if nums[i-1] <= nums[i] else i
        ans = []
        for l, r in queries:
            extra = max(0, end[r]-r-1)
            ans.append(suffix[l]-suffix[r+1]-extra*(r-max(l, begin[r])+1))
        return ans
