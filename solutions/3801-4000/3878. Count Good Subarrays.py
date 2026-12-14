from typing import List


class Solution:
    def countGoodSubarrays(self, nums: List[int]) -> int:
        last, groups = {}, {}
        ans = 0
        for i, x in enumerate(nums):
            last[x] = i
            nxt = {x: i}
            for y, lo in groups.items():
                nxt[y | x] = lo
            groups = nxt
            hi = i
            for y, lo in groups.items():
                ans += max(0, min(hi, last.get(y, -1))-lo+1)
                hi = lo-1
        return ans
