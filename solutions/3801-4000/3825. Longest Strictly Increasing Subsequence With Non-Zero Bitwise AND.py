from typing import List


class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        from bisect import bisect_left
        ans = 0
        for i in range(max(nums).bit_length()):
            tails = []
            for x in nums:
                if x >> i & 1:
                    j = bisect_left(tails, x)
                    if j == len(tails):
                        tails.append(x)
                    else:
                        tails[j] = x
            ans = max(ans, len(tails))
        return ans
