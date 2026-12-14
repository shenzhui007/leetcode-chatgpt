from typing import List


class Solution:
    def countStaircase(self, nums: List[int]) -> int:
        order = {}
        ans = 0
        n = len(nums)
        for i in range(n - 1, -1, -1):
            x = nums[i]
            pos = order.pop(x, [])
            pos.append(i)
            order[x] = pos
            end = i - 1
            required = i
            for rank, indices in enumerate(reversed(order.values()), 1):
                end += rank
                if end >= n or len(indices) < rank:
                    break
                required = max(required, indices[-rank])
                ans += required <= end
        return ans
