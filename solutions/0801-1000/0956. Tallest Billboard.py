from typing import List


class Solution:
    def tallestBillboard(self, rods: List[int]) -> int:
        # dp[difference] stores the largest shorter support.
        dp = {0: 0}
        for rod in rods:
            nxt = dp.copy()
            for diff, short in dp.items():
                nxt[diff + rod] = max(nxt.get(diff + rod, 0), short)
                new_diff = abs(diff - rod)
                new_short = short + min(diff, rod)
                nxt[new_diff] = max(nxt.get(new_diff, 0), new_short)
            dp = nxt
        return dp[0]
