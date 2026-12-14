from typing import List


class Solution:
    def countConsistent(self, nums: List[int]) -> int:
        last = {}
        groups = {}
        ans = 0
        for i, x in enumerate(nums):
            last[x] = i
            nxt = {x: i}
            for bits, start in groups.items():
                nxt[bits & x] = start
            end = i
            for bits, start in nxt.items():
                ans += max(0, min(end, last.get(bits, -1)) - start + 1)
                end = start - 1
            groups = nxt
        return ans
