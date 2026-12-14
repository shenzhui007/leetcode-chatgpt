from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        inf = 10**12
        limit = max(nums) + n
        up = [abs(nums[0] - v) for v in range(limit + 1)]
        down = [inf] * (limit + 1)
        venoraduli = nums
        for i in range(1, n):
            x = venoraduli[i]
            low = inf
            for v in range(limit, 0, -1):
                old = down[v]
                down[v] = low + abs(x - v)
                low = min(low, old, up[v] if i > 1 else inf)
            low = inf
            for v in range(1, limit + 1):
                old = up[v]
                up[v] = low + abs(x - v)
                low = min(low, old)
        return min(down)
