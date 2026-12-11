from typing import List


class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        best = length = 1
        previous = 0
        for i in range(1, len(arr)):
            sign = (arr[i] > arr[i - 1]) - (arr[i] < arr[i - 1])
            if not sign:
                length = 1
            elif sign == -previous:
                length += 1
            else:
                length = 2
            best = max(best, length)
            previous = sign
        return best
