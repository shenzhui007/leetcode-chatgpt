from typing import List

class Solution:
    def findLengthOfShortestSubarray(self, arr: List[int]) -> int:
        n = len(arr)
        right = n - 1
        while right and arr[right - 1] <= arr[right]:
            right -= 1
        if right == 0:
            return 0

        best = right
        for left in range(n):
            if left and arr[left - 1] > arr[left]:
                break
            while right < n and arr[right] < arr[left]:
                right += 1
            best = min(best, right - left - 1)
        return best
