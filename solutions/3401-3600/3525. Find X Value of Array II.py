from typing import List


class Solution:
    def resultArray(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        def leaf(x):
            counts = [0]*k
            counts[x%k] = 1
            return x%k, counts

        def merge(a, b):
            x, counts = a
            result = counts.copy()
            for i, c in enumerate(b[1]):
                result[i*x%k] += c
            return x*b[0]%k, result

        n = 1
        while n < len(nums):
            n *= 2
        empty = (1, [0]*k)
        tree = [empty]*(2*n)
        for i, x in enumerate(nums):
            tree[n+i] = leaf(x)
        for i in range(n-1, 0, -1):
            tree[i] = merge(tree[2*i], tree[2*i+1])
        ans = []
        for idx, val, start, x in queries:
            i = n+idx
            tree[i] = leaf(val)
            while i > 1:
                i //= 2
                tree[i] = merge(tree[2*i], tree[2*i+1])
            i = n+start
            acc = empty
            right = 2*n
            while i < right:
                if i%2:
                    acc = merge(acc, tree[i])
                    i += 1
                i //= 2
                right //= 2
            ans.append(acc[1][x])
        return ans
