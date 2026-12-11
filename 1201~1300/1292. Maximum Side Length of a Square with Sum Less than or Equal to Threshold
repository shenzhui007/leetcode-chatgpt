from typing import List


class Solution:
    def maxSideLength(self, mat: List[List[int]], threshold: int) -> int:
        m,n=len(mat),len(mat[0])
        prefix=[[0]*(n+1) for _ in range(m+1)]
        best=0
        for r in range(1,m+1):
            running=0
            for c in range(1,n+1):
                running+=mat[r-1][c-1]
                prefix[r][c]=prefix[r-1][c]+running
                size=best+1
                if r>=size and c>=size:
                    total=prefix[r][c]-prefix[r-size][c]-prefix[r][c-size]+prefix[r-size][c-size]
                    if total<=threshold:
                        best=size
        return best
