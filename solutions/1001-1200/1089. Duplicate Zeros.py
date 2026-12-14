from typing import List


class Solution:
    def duplicateZeros(self, arr: List[int]) -> None:
        n = len(arr)
        j = n + arr.count(0) - 1
        for i in range(n-1,-1,-1):
            if j < n:
                arr[j] = arr[i]
            j -= 1
            if arr[i] == 0:
                if j < n:
                    arr[j] = 0
                j -= 1
