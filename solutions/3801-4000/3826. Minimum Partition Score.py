from typing import List


class Solution:
    def minPartitionScore(self, nums: List[int], k: int) -> int:
        from itertools import accumulate
        from collections import deque
        p = list(accumulate(nums, initial=0))
        n = len(nums)
        dp = [x*x for x in p]
        for t in range(2, k+1):
            hull = deque()
            nxt = [0]*(n+1)
            for i in range(t, n-k+t+1):
                x = p[i]
                m = -2*p[i-1]
                b = dp[i-1]+p[i-1]**2
                while len(hull) >= 2:
                    u, v = hull[-2]
                    w, z = hull[-1]
                    if (z-v)*(w-m) < (b-z)*(u-w):
                        break
                    hull.pop()
                hull.append((m, b))
                while len(hull) >= 2:
                    u, v = hull[0]
                    w, z = hull[1]
                    if u*x+v < w*x+z:
                        break
                    hull.popleft()
                nxt[i] = x*x+hull[0][0]*x+hull[0][1]
            dp = nxt
        return (dp[n]+p[n])//2
