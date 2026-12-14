from typing import List

class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        i,j=len(grid)-1,0
        ans=0
        while i>=0 and j<len(grid[0]):
            if grid[i][j]<0:
                ans+=len(grid[0])-j
                i-=1
            else:
                j+=1
        # The negative suffix boundary cannot move left in an earlier row.
        return ans
