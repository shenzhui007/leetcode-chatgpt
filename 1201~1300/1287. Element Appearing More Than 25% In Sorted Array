from typing import List


class Solution:
    def findSpecialInteger(self, arr: List[int]) -> int:
        step=len(arr)//4
        for i in range(len(arr)-step):
            if arr[i]==arr[i+step]:
                return arr[i]
