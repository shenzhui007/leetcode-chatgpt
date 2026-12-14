from typing import List


class Solution:
    def goodSubtreeSum(self, vals: List[int], par: List[int]) -> int:
        children = [[] for _ in vals]
        for i in range(1, len(vals)):
            children[par[i]].append(i)
        order = [0]
        for i in order:
            order.extend(children[i])
        tables = {}
        ans = 0
        for i in reversed(order):
            dp = {0: 0}
            digits = str(vals[i])
            if len(set(digits)) == len(digits):
                dp[sum(1 << int(c) for c in digits)] = vals[i]
            for child in children[i]:
                other = tables.pop(child)
                nxt = dp.copy()
                for a, x in dp.items():
                    for b, y in other.items():
                        if not a & b:
                            nxt[a | b] = max(nxt.get(a | b, 0), x+y)
                dp = nxt
            tables[i] = dp
            ans += max(dp.values())
        return ans % 1000000007
