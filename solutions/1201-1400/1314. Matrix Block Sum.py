from typing import List


class Solution:
    def matrixBlockSum(self, mat: List[List[int]], k: int) -> List[List[int]]:
        m,n=len(mat),len(mat[0])
        prefix=[[0]*(n+1) for _ in range(m+1)]
        for r,row in enumerate(mat,1):
            running=0
            for c,value in enumerate(row,1):
                running+=value
                prefix[r][c]=prefix[r-1][c]+running
        answer=[[0]*n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                a,b=max(0,r-k),max(0,c-k)
                x,y=min(m,r+k+1),min(n,c+k+1)
                answer[r][c]=prefix[x][y]-prefix[a][y]-prefix[x][b]+prefix[a][b]
        return answer
