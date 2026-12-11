from typing import List

class Solution:
    def platesBetweenCandles(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        left = [-1]*n
        right = [n]*n
        prefix = [0]*(n+1)
        last = -1
        for i,c in enumerate(s):
            if c == '|':
                last = i
            left[i] = last
            prefix[i+1] = prefix[i]+(c == '*')
        last = n
        for i in range(n-1,-1,-1):
            if s[i] == '|':
                last = i
            right[i] = last
        return [prefix[left[r]]-prefix[right[l]] if right[l] < left[r] else 0
                for l,r in queries]
