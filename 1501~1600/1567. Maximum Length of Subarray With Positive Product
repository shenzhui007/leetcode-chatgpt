from typing import List

class Solution:
    def getMaxLen(self, nums: List[int]) -> int:
        positive = negative = best = 0
        for value in nums:
            if value > 0:
                positive += 1
                if negative:
                    negative += 1
            elif value < 0:
                positive, negative = (negative + 1 if negative else 0), positive + 1
            else:
                positive = negative = 0
            best = max(best, positive)
        return best
