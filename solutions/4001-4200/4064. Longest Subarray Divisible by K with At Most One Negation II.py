from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], k: int) -> int:
        first = {0: 0}
        total = best = 0
        ends = {}
        positions = [[] for _ in range(k)]
        for i, x in enumerate(nums, 1):
            positions[2 * x % k].append(i)
            total = (total + x) % k
            first.setdefault(total, i)
            ends[total] = i
        from bisect import bisect_right
        ordered = sorted(ends.items(), key=lambda item: -item[1])
        for r, i in first.items():
            for s, j in ordered:
                if j - i <= best:
                    break
                pos = positions[(s - r) % k]
                if r == s or bisect_right(pos, i) < bisect_right(pos, j):
                    best = j - i
                    break
        return best
