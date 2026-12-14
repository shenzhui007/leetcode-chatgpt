from typing import List


class Solution:
    def maxXor(self, nums: List[int], k: int) -> int:
        from collections import deque
        lo, hi = deque(), deque()
        latest = [-1]*65536
        left = ans = x = 0
        for i, v in enumerate(nums):
            node = 1
            for j in reversed(range(15)):
                node = 2*node+((x >> j) & 1)
                latest[node] = i
            x ^= v
            while lo and nums[lo[-1]] >= v:
                lo.pop()
            while hi and nums[hi[-1]] <= v:
                hi.pop()
            lo.append(i)
            hi.append(i)
            while nums[hi[0]]-nums[lo[0]] > k:
                if lo[0] == left:
                    lo.popleft()
                if hi[0] == left:
                    hi.popleft()
                left += 1
            node = 1
            for j in reversed(range(15)):
                want = 2*node+1-((x >> j) & 1)
                node = want if latest[want] >= left else want ^ 1
            ans = max(ans, x ^ (node-32768))
        return ans
