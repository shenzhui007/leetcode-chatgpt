from array import array
from typing import List

class Solution:
    def minDifference(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        distinct = sorted(set(nums))
        prefix = {}
        for value in distinct:
            counts = array('I', [0])
            total = 0
            for num in nums:
                total += num == value
                counts.append(total)
            prefix[value] = counts
        answer = []
        for left, right in queries:
            previous = None
            best = 101
            for value in distinct:
                counts = prefix[value]
                if counts[left] == counts[right + 1]:
                    continue
                if previous is not None:
                    best = min(best, value - previous)
                    if best == 1:
                        break
                previous = value
            answer.append(-1 if best == 101 else best)
        return answer
