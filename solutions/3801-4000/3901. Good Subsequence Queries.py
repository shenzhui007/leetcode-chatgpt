from typing import List


class Solution:
    def countGoodSubseq(self, nums: List[int], p: int, queries: List[List[int]]) -> int:
        from math import gcd
        n = len(nums)
        bound = max(max(nums), max(x for _, x in queries)).bit_length()
        tree = [0]*n+[x if x%p == 0 else 0 for x in nums]
        for i in range(n-1, 0, -1):
            tree[i] = gcd(tree[2*i], tree[2*i+1])

        def proper():
            if n > bound:
                return True
            suffix = [0]
            for x in reversed(tree[n:]):
                suffix.append(gcd(x, suffix[-1]))
            left = 0
            for j in range(n):
                if gcd(left, suffix[n-j-1]) == p:
                    return True
                left = gcd(left, tree[n+j])
            return False

        ans = 0
        for i, x in queries:
            i += n
            tree[i] = x if x%p == 0 else 0
            while i > 1:
                i //= 2
                tree[i] = gcd(tree[2*i], tree[2*i+1])
            ans += tree[1] == p and proper()
        return ans
