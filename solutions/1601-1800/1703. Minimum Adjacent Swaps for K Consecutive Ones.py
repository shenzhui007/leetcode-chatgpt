from itertools import accumulate
from typing import List

class Solution:
    def minMoves(self, nums: List[int], k: int) -> int:
        positions = [i for i, value in enumerate(nums) if value]
        adjusted = [position - i for i, position in enumerate(positions)]
        prefix = [0] + list(accumulate(adjusted))
        best = float('inf')
        for left in range(len(adjusted) - k + 1):
            right = left + k
            middle = left + k // 2
            median = adjusted[middle]
            cost = median * (middle - left) - (prefix[middle] - prefix[left])
            cost += prefix[right] - prefix[middle + 1] - median * (right - middle - 1)
            best = min(best, cost)
        return best
