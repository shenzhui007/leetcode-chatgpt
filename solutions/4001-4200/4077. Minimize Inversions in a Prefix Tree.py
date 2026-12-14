from typing import List


class Solution:
    def minInversions(self, words: List[str], target: List[int]) -> int:
        def visit(ids, depth):
            if len(ids) < 2:
                return 0
            groups = {}
            forced = 0
            for pos, i in enumerate(ids):
                if len(words[i]) == depth:
                    forced = pos
                else:
                    groups.setdefault(words[i][depth], []).append(i)
            children = list(groups.values())
            ans = forced + sum(visit(group, depth + 1) for group in children)
            m = len(children)
            if m < 2:
                return ans
            index = {c: j for j, c in enumerate(groups)}
            seen = [0] * m
            cost = [[0] * m for _ in range(m)]
            for i in ids:
                if len(words[i]) > depth:
                    j = index[words[i][depth]]
                    for t in range(m):
                        cost[j][t] += seen[t]
                    seen[j] += 1
            sums = {}
            for j, row in enumerate(cost):
                values = [0]
                for v in row:
                    values += [x + v for x in values]
                sums[1 << j] = values
            dp = [0] * (1 << m)
            for mask in range(1, 1 << m):
                bits = mask
                best = 10**12
                while bits:
                    bit = bits & -bits
                    rest = mask ^ bit
                    value = dp[rest] + sums[bit][rest]
                    if value < best:
                        best = value
                    bits -= bit
                dp[mask] = best
            return ans + dp[-1]

        return visit(target, 0)
