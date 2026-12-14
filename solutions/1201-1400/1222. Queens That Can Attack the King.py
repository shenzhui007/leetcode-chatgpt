from typing import List


class Solution:
    def queensAttacktheKing(self, queens: List[List[int]], king: List[int]) -> List[List[int]]:
        occupied=set(map(tuple,queens))
        result=[]
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr==dc==0:
                    continue
                r,c=king[0]+dr,king[1]+dc
                while 0<=r<8 and 0<=c<8:
                    if (r,c) in occupied:
                        result.append([r,c])
                        break
                    r+=dr
                    c+=dc
        return result
