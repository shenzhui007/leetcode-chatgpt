from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pred = [0]*n
        for a, b in edges:
            pred[b] |= 1 << a
        full = (1 << n)-1
        dp = [-1]*(full+1)
        dp[0] = 0
        for mask in range(full):
            if dp[mask] < 0:
                continue
            pos = mask.bit_count()+1
            left = full ^ mask
            while left:
                bit = left & -left
                left -= bit
                i = bit.bit_length()-1
                if pred[i] & mask == pred[i]:
                    nxt = mask | bit
                    dp[nxt] = max(dp[nxt], dp[mask] + pos*score[i])
        return dp[-1]
