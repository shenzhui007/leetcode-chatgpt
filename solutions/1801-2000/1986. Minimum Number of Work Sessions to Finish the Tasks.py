from typing import List

class Solution:
    def minSessions(self, tasks: List[int], sessionTime: int) -> int:
        n = len(tasks)
        dp = [(n+1,0)]*(1<<n)
        dp[0] = (1,0)
        for mask in range(1,1<<n):
            best = (n+1,0)
            bits = mask
            while bits:
                bit = bits & -bits
                bits -= bit
                i = bit.bit_length()-1
                sessions,used = dp[mask ^ bit]
                if used+tasks[i] <= sessionTime:
                    candidate = (sessions,used+tasks[i])
                else:
                    candidate = (sessions+1,tasks[i])
                best = min(best,candidate)
            dp[mask] = best
        return dp[-1][0]
