from typing import List

class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        lo, hi = arrays[0][0], arrays[0][-1]
        ans = 0
        for a in arrays[1:]:
            ans = max(ans, a[-1] - lo, hi - a[0])
            lo, hi = min(lo, a[0]), max(hi, a[-1])
        return ans
