from typing import List


class Solution:
    def numberOfEdgesAdded(self, n: int, edges: List[List[int]]) -> int:
        p = [-1]*n
        parity = [0]*n

        def find(i):
            x = 0
            while p[i] >= 0:
                x ^= parity[i]
                i = p[i]
            return i, x

        ans = 0
        for u, v, w in edges:
            a, x = find(u)
            b, y = find(v)
            z = x ^ y ^ w
            if a == b:
                ans += z == 0
                continue
            if p[a] > p[b]:
                a, b = b, a
            p[a] += p[b]
            p[b], parity[b] = a, z
            ans += 1
        return ans
