from typing import List

class Solution:
    def containsPattern(self, arr: List[int], m: int, k: int) -> bool:
        if k == 1:
            return len(arr) >= m
        matches = 0
        for i in range(m, len(arr)):
            matches = matches + 1 if arr[i] == arr[i - m] else 0
            if matches >= m * (k - 1):
                return True
        return False
