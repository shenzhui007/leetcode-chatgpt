from typing import List

class Solution:
    def closestToTarget(self, arr: List[int], target: int) -> int:
        best = abs(arr[0] - target)
        suffixes = set()
        for value in arr:
            suffixes = {value} | {previous & value for previous in suffixes}
            best = min(best, min(abs(total - target) for total in suffixes))
            if best == 0:
                return 0
        return best
