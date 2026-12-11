from typing import List


class Solution:
    def maxAbsValExpr(self, arr1: List[int], arr2: List[int]) -> int:
        answer = 0
        for s in (-1,1):
            for t in (-1,1):
                low = float("inf")
                high = -low
                for i,(a,b) in enumerate(zip(arr1,arr2)):
                    value = s*a+t*b+i
                    low = min(low,value)
                    high = max(high,value)
                answer = max(answer,high-low)
        return answer
