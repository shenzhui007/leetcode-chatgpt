from typing import List


class Solution:
    def perfectPairs(self, nums: List[int]) -> int:
        a = sorted(map(abs, nums))
        left = ans = 0
        for i, x in enumerate(a):
            while 2*a[left] < x:
                left += 1
            ans += i-left
        return ans
