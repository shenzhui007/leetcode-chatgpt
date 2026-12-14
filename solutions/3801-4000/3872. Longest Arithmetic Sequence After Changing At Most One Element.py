from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        def runs(a):
            r = [1, 2]
            for i in range(2, n):
                r.append(r[-1]+1 if a[i]+a[i-2] == 2*a[i-1] else 2)
            return r

        left = runs(nums)
        right = runs(nums[::-1])[::-1]
        ans = min(n, max(left)+1)
        for i in range(1, n-1):
            gap = nums[i+1]-nums[i-1]
            if gap%2:
                continue
            d = gap//2
            a = left[i-1] if i >= 2 and nums[i-1]-nums[i-2] == d else 1
            b = right[i+1] if i+2 < n and nums[i+2]-nums[i+1] == d else 1
            ans = max(ans, a+b+1)
        return ans
