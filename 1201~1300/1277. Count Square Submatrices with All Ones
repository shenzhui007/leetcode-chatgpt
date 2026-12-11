from typing import List


class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        dp=[0]*(len(matrix[0])+1)
        answer=0
        for row in matrix:
            diagonal=0
            for c,value in enumerate(row,1):
                old=dp[c]
                dp[c]=1+min(dp[c],dp[c-1],diagonal) if value else 0
                answer+=dp[c]
                diagonal=old
        return answer
