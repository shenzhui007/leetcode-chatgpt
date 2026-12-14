from typing import List

class Solution:
    def findArray(self, pref: List[int]) -> List[int]:
        result = []
        previous = 0
        for current in pref:
            result.append(current ^ previous)
            previous = current
        return result
