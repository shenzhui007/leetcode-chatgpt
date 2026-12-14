from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int], k: int) -> int:
        m = max(nums)+1
        low, high = [0]*m, [0]*m
        up, down = [], []

        def put(t, i, v):
            while i < m:
                t[i] = max(t[i], v)
                i += i & -i

        def get(t, i):
            v = 0
            while i:
                v = max(v, t[i])
                i &= i-1
            return v

        for i, x in enumerate(nums):
            if i >= k:
                y = nums[i-k]
                put(low, y, down[i-k])
                put(high, m-y, up[i-k])
            up.append(x+get(low, x-1))
            down.append(x+get(high, m-x-1))
        return max(max(up), max(down))
