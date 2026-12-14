from typing import List

class Solution:
    def minSumOfLengths(self, arr: List[int], target: int) -> int:
        infinity = len(arr) + 1
        shortest = [infinity] * (len(arr) + 1)
        left = total = 0
        best = infinity
        for right, value in enumerate(arr):
            total += value
            while total > target:
                total -= arr[left]
                left += 1
            shortest[right + 1] = shortest[right]
            if total == target:
                width = right - left + 1
                best = min(best, width + shortest[left])
                shortest[right + 1] = min(shortest[right + 1], width)
        return best if best < infinity else -1
