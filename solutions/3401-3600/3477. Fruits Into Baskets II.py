from typing import List


class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        size = 1
        while size < len(baskets):
            size *= 2
        tree = [0]*(2*size)
        tree[size:size+len(baskets)] = baskets
        for i in range(size-1, 0, -1):
            tree[i] = max(tree[2*i], tree[2*i+1])
        ans = 0
        for x in fruits:
            if tree[1] < x:
                ans += 1
                continue
            i = 1
            while i < size:
                i *= 2
                if tree[i] < x:
                    i += 1
            tree[i] = 0
            while i > 1:
                i //= 2
                tree[i] = max(tree[2*i], tree[2*i+1])
        return ans
