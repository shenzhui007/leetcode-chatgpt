from typing import List

class Solution:
    def maximumEvenSplit(self, finalSum: int) -> List[int]:
        if finalSum % 2:
            return []
        result = []
        next_even = 2
        while next_even <= finalSum:
            result.append(next_even)
            finalSum -= next_even
            next_even += 2
        result[-1] += finalSum
        return result
