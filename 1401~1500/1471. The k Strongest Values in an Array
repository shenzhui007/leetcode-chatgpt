from typing import List

class Solution:
    def getStrongest(self, arr: List[int], k: int) -> List[int]:
        values = sorted(arr)
        median = values[(len(values) - 1) // 2]
        left, right = 0, len(values) - 1
        result = []
        for _ in range(k):
            if median - values[left] > values[right] - median:
                result.append(values[left])
                left += 1
            else:
                result.append(values[right])
                right -= 1
        return result
