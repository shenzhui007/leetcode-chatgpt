from typing import List


class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        from collections import deque
        blocks = deque()
        cost = ans = 0
        right = len(nums)-1
        for i in range(right, -1, -1):
            x = nums[i]
            size = 1
            while blocks and blocks[-1][0] <= x:
                y, count = blocks.pop()
                cost += (x-y)*count
                size += count
            blocks.append((x, size))
            while cost > k:
                y, count = blocks.popleft()
                cost -= y - nums[right]
                right -= 1
                if count > 1:
                    blocks.appendleft((y, count-1))
            ans += right-i+1
        return ans
