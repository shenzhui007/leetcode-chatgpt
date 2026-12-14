from typing import List


class Solution:
    def longestMountain(self, arr: List[int]) -> int:
        up = down = best = 0
        for i in range(1, len(arr)):
            if arr[i] == arr[i - 1] or (down and arr[i] > arr[i - 1]):
                up = down = 0
            if arr[i] > arr[i - 1]:
                up += 1
            elif arr[i] < arr[i - 1]:
                down += 1
            if up and down:
                best = max(best, up + down + 1)
        return best
