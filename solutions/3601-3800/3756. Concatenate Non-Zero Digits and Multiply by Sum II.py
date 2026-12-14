from typing import List


class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        mod = 1000000007
        sums, vals, counts, powers = [0], [0], [0], [1]
        for x in map(int, s):
            sums.append(sums[-1]+x)
            vals.append((10*vals[-1]+x)%mod if x else vals[-1])
            counts.append(counts[-1]+bool(x))
            powers.append(10*powers[-1]%mod)
        ans = []
        for l, r in queries:
            j = r+1
            v = vals[j]-vals[l]*powers[counts[j]-counts[l]]
            ans.append(v*(sums[j]-sums[l])%mod)
        return ans
