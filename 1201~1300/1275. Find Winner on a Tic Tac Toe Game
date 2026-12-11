from typing import List


class Solution:
    def tictactoe(self, moves: List[List[int]]) -> str:
        rows=[0]*3
        cols=[0]*3
        main=anti=0
        for i,(r,c) in enumerate(moves):
            sign=1 if i%2==0 else -1
            rows[r]+=sign
            cols[c]+=sign
            if r==c:
                main+=sign
            if r+c==2:
                anti+=sign
            if any(abs(v)==3 for v in (rows[r],cols[c],main,anti)):
                return "A" if sign==1 else "B"
        return "Draw" if len(moves)==9 else "Pending"
