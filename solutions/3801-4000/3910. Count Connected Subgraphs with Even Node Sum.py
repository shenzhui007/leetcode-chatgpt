from typing import List


class Solution:
    def evenSumSubgraphs(self, nums: List[int], edges: List[List[int]]) -> int:
        n = len(nums)
        adj = [0]*n
        for i, j in edges:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
        odd = sum(x << i for i, x in enumerate(nums))
        ans = 0
        for mask in range(1, 1 << n):
            if (mask & odd).bit_count()%2:
                continue
            todo = mask & -mask
            left = mask
            while todo:
                bit = todo & -todo
                left ^= bit
                todo = (todo | adj[bit.bit_length()-1]) & left
            ans += not left
        return ans
