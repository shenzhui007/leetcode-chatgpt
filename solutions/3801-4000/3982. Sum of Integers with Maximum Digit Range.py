from typing import List


class Solution:
    def maxDigitRange(self, nums: List[int]) -> int:
        best = -1
        for x in nums:
            s = str(x)
            delta = int(max(s))-int(min(s))
            if delta > best:
                best, ans = delta, x
            elif delta == best:
                ans += x
        return ans
