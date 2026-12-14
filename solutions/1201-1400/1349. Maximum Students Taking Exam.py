from typing import List

class Solution:
    def maxStudents(self, seats: List[List[str]]) -> int:
        n=len(seats[0])
        dp={0:0}
        valid=[s for s in range(1<<n) if not s & (s<<1)]
        for row in seats:
            avail=sum(1<<i for i,c in enumerate(row) if c=='.')
            nxt={}
            for s in valid:
                if s & ~avail:
                    continue
                nxt[s]=s.bit_count()+max(v for p,v in dp.items()
                                        if not (s & ((p<<1)|(p>>1))))
            dp=nxt
        return max(dp.values())
