from typing import List


class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefixes = set()
        for x in arr1:
            while x and x not in prefixes:
                prefixes.add(x)
                x //= 10

        best = 0
        for x in arr2:
            while x and x not in prefixes:
                x //= 10
            if x > best:
                best = x
        return len(str(best)) if best else 0
