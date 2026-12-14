from typing import List


class Solution:
    def countArrays(self, digitSum: List[int]) -> int:
        groups = [[] for _ in range(51)]
        for x in range(5001):
            groups[sum(map(int, str(x)))].append(x)
        dp = [(0, 1)]
        for s in digitSum:
            i = total = 0
            nxt = []
            for x in groups[s]:
                while i < len(dp) and dp[i][0] <= x:
                    total += dp[i][1]
                    i += 1
                nxt.append((x, total%1000000007))
            dp = nxt
        return sum(v for _, v in dp)%1000000007
