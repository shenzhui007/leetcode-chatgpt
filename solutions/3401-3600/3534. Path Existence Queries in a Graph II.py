from typing import List


class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        from bisect import bisect_right
        order = sorted(range(n), key=nums.__getitem__)
        rank = [0]*n
        values = sorted(nums)
        for i, x in enumerate(order):
            rank[x] = i
        jumps = [[bisect_right(values, v+maxDiff)-1 for v in values]]
        for _ in range(n.bit_length()):
            row = jumps[-1]
            jumps.append([row[j] for j in row])
        ans = []
        for u, v in queries:
            a, b = sorted((rank[u], rank[v]))
            if a == b:
                ans.append(0)
            elif jumps[-1][a] < b:
                ans.append(-1)
            else:
                count = 1
                for i in reversed(range(len(jumps))):
                    if jumps[i][a] < b:
                        a = jumps[i][a]
                        count += 1 << i
                ans.append(count)
        return ans
