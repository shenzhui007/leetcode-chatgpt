from typing import List

class Solution:
    def checkMove(self, board: List[List[str]], rMove: int, cMove: int, color: str) -> bool:
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr == dc == 0:
                    continue
                r,c = rMove+dr,cMove+dc
                length = 0
                while 0 <= r < 8 and 0 <= c < 8 and board[r][c] not in ('.',color):
                    length += 1
                    r,c = r+dr,c+dc
                if length and 0 <= r < 8 and 0 <= c < 8 and board[r][c] == color:
                    return True
        return False
