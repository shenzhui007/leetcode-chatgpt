from typing import List
from collections import defaultdict

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: List[List[int]]) -> int:
        rows=defaultdict(int)
        for r,c in reservedSeats:
            rows[r]|=1<<(c-1)
        ans=2*(n-len(rows))
        for mask in rows.values():
            l=not mask & 0b0000011110
            m=not mask & 0b0001111000
            r=not mask & 0b0111100000
            ans+=2 if l and r else int(l or m or r)
        return ans
