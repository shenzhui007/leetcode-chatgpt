from typing import List


class Solution:
    def maximumSum(self, nums: List[int], m: int, l: int, r: int) -> int:
        from collections import deque
        from itertools import accumulate
        pref = list(accumulate(nums, initial=0))
        n = len(nums)
        m = min(m, n//l)

        def solve(fee):
            dp = [(0, 0)]*(n+1)
            q = deque()
            for i in range(l, n+1):
                j = i-l
                entry = (dp[j][0]-pref[j], dp[j][1], j)
                while q and q[-1] <= entry:
                    q.pop()
                q.append(entry)
                if q[0][2] < i-r:
                    q.popleft()
                v, c, _ = q[0]
                dp[i] = max(dp[i-1], (v+pref[i]-fee, c+1))
            return dp[n]

        value, count = solve(0)
        if not count:
            return self.single(pref, l, r)
        if count <= m:
            return value
        lo, hi = 0, value//m+1
        while lo+1 < hi:
            mid = (lo+hi)//2
            if solve(mid)[1] >= m:
                lo = mid
            else:
                hi = mid
        return solve(lo)[0]+lo*m

    def single(self, pref, l, r):
        from collections import deque
        q = deque()
        ans = -10**18
        for i in range(l, len(pref)):
            while q and pref[q[-1]] >= pref[i-l]:
                q.pop()
            q.append(i-l)
            if q[0] < i-r:
                q.popleft()
            ans = max(ans, pref[i]-pref[q[0]])
        return ans
