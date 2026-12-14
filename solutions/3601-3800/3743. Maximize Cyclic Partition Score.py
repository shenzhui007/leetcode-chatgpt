from typing import List


class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        k = min(k, len(nums)//2)
        neg = -10**18
        ans = 0
        for start in range(3):
            states = [[neg]*(k+1) for _ in range(3)]
            states[start][0] = 0
            done, plus, minus = states
            for x in nums:
                plus[k] = max(plus[k], done[k]+x)
                minus[k] = max(minus[k], done[k]-x)
                for j in range(k, 0, -1):
                    done[j] = max(done[j], plus[j-1]-x, minus[j-1]+x)
                    plus[j-1] = max(plus[j-1], done[j-1]+x)
                    minus[j-1] = max(minus[j-1], done[j-1]-x)
            ans = max(ans, max(states[start]))
        return ans
