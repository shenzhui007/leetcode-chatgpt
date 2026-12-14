from typing import List


class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr=sorted(arr)
        best=float("inf")
        result=[]
        for i in range(1,len(arr)):
            difference=arr[i]-arr[i-1]
            if difference<best:
                best=difference
                result=[]
            if difference==best:
                result.append([arr[i-1],arr[i]])
        return result
