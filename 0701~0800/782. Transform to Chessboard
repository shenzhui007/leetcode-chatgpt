from typing import List

class Solution:
    def movesToChessboard(self, board: List[List[int]]) -> int:
        n=len(board)
        for i in range(n):
            for j in range(n):
                if board[0][0]^board[i][0]^board[0][j]^board[i][j]:
                    return -1
        def moves(bits):
            count=sum(bits)
            if not n//2<=count<=(n+1)//2:
                return -1
            candidates=[]
            for start in (0,1):
                if sum(start^(i%2) for i in range(n))==count:
                    candidates.append(sum(x!=(start^(i%2)) for i,x in enumerate(bits))//2)
            return min(candidates)
        a,b=moves(board[0]),moves([r[0] for r in board])
        return -1 if min(a,b)<0 else a+b
