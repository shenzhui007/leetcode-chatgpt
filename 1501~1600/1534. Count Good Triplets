from typing import List

class Solution:
    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        count = 0
        for i, first in enumerate(arr):
            for j in range(i + 1, len(arr)):
                second = arr[j]
                if abs(first - second) <= a:
                    for k in range(j + 1, len(arr)):
                        third = arr[k]
                        count += abs(second - third) <= b and abs(first - third) <= c
        return count
