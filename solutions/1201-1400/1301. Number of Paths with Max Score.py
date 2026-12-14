from typing import List


class Solution:
    def pathsWithMaxScore(self, board: List[str]) -> List[int]:
        n=len(board)
        mod=10**9+7
        score=[[-1]*(n+1) for _ in range(n+1)]
        ways=[[0]*(n+1) for _ in range(n+1)]
        score[n-1][n-1]=0
        ways[n-1][n-1]=1
        for r in range(n-1,-1,-1):
            for c in range(n-1,-1,-1):
                ch=board[r][c]
                if ch in "XS":
                    continue
                neighbors=((r+1,c),(r,c+1),(r+1,c+1))
                best=max(score[x][y] for x,y in neighbors)
                if best>=0:
                    score[r][c]=best+(int(ch) if ch!="E" else 0)
                    ways[r][c]=sum(ways[x][y] for x,y in neighbors if score[x][y]==best)%mod
        return [max(0,score[0][0]),ways[0][0]]
