from typing import List
from itertools import combinations
from bisect import bisect_left

class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        n = len(nums)//2
        left,right = nums[:n],nums[n:]
        total = sum(nums)
        best = float('inf')
        for count in range(n+1):
            sums = sorted(map(sum,combinations(right,n-count)))
            for group in combinations(left,count):
                x = sum(group)
                j = bisect_left(sums,total//2-x)
                for i in (j-1,j):
                    if 0 <= i < len(sums):
                        best = min(best,abs(total-2*(x+sums[i])))
        return best
