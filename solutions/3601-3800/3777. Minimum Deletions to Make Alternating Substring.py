from typing import List


class Solution:
    def minDeletions(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        tree = [0]*n
        equal = [False]+[a == b for a, b in zip(s, s[1:])]

        def add(i, d):
            while i < n:
                tree[i] += d
                i += i & -i

        def prefix(i):
            total = 0
            while i:
                total += tree[i]
                i &= i-1
            return total

        for i in range(1, n):
            if equal[i]:
                add(i, 1)
        ans = []
        for q in queries:
            if q[0] == 1:
                for i in (q[1], q[1]+1):
                    if 0 < i < n:
                        add(i, -1 if equal[i] else 1)
                        equal[i] = not equal[i]
            else:
                ans.append(prefix(q[2])-prefix(q[1]))
        return ans
