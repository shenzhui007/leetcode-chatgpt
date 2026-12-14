from typing import List


class Solution:
    def getSum(self, nums: List[int]) -> int:
        from itertools import accumulate
        pref = list(accumulate(nums, initial=0))
        a = [0]
        for x in nums:
            a.extend((x, 0))
        radius = [0]*len(a)
        center = end = best = 0
        for i in range(len(a)):
            r = min(end-i, radius[2*center-i]) if i < end else 0
            while i > r and i+r+1 < len(a) and a[i-r-1] == a[i+r+1]:
                r += 1
            radius[i] = r
            if i+r > end:
                center, end = i, i+r
            best = max(best, pref[(i+r)//2]-pref[(i-r)//2])
        return best
