from typing import List

class Solution:
    def findLatestStep(self, arr: List[int], m: int) -> int:
        lengths = [0] * (len(arr) + 2)
        matching = 0
        latest = -1
        for step, index in enumerate(arr, 1):
            left, right = lengths[index - 1], lengths[index + 1]
            merged = left + 1 + right
            lengths[index - left] = lengths[index + right] = merged
            matching += (merged == m) - (left == m) - (right == m)
            if matching:
                latest = step
        return latest
