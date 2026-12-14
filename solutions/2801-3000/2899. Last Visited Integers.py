from typing import List


class Solution:
    def lastVisitedIntegers(self, nums: List[int]) -> List[int]:
        history = []
        result = []
        offset = 0
        for x in nums:
            if x == -1:
                offset += 1
                result.append(history[-offset] if offset <= len(history) else -1)
            else:
                history.append(x)
                offset = 0
        return result
