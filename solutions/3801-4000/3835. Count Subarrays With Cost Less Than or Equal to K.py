from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        from collections import deque
        lo, hi = deque(), deque()
        left = ans = 0
        for i, x in enumerate(nums):
            while lo and nums[lo[-1]] >= x:
                lo.pop()
            while hi and nums[hi[-1]] <= x:
                hi.pop()
            lo.append(i)
            hi.append(i)
            while (nums[hi[0]]-nums[lo[0]])*(i-left+1) > k:
                if lo[0] == left:
                    lo.popleft()
                if hi[0] == left:
                    hi.popleft()
                left += 1
            ans += i-left+1
        return ans
