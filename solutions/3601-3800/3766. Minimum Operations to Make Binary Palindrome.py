from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> List[int]:
        from bisect import bisect_left
        pal = [x for x in range(1 << max(nums).bit_length()) if bin(x)[2:] == bin(x)[:1:-1]]
        ans = []
        for x in nums:
            i = bisect_left(pal, x)
            ans.append(min(x-pal[i-1], pal[i]-x))
        return ans
