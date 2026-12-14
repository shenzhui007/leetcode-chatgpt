from typing import List


class Solution:
    def maxValue(self, nums1: List[int], nums0: List[int]) -> int:
        mod = 1000000007
        ans = 0
        for a, b in sorted(zip(nums1, nums0), key=lambda p: (p[1] > 0, -p[0], p[1])):
            ans = ((ans+1)*pow(2, a, mod)-1)*pow(2, b, mod)%mod
        return ans
