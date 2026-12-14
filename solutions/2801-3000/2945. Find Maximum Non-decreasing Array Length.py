from collections import deque
from typing import List


class Solution:
    def findMaximumLength(self, nums: List[int]) -> int:
        # Entries hold the next required prefix sum, cut prefix sum and segment count.
        cuts = deque([(0, 0, 0)])
        prefix = 0
        for x in nums:
            prefix += x
            while len(cuts) > 1 and cuts[1][0] <= prefix:
                cuts.popleft()
            _, previous, count = cuts[0]
            needed = prefix + (prefix - previous)
            while cuts and cuts[-1][0] >= needed:
                cuts.pop()
            cuts.append((needed, prefix, count + 1))
        return cuts[-1][2]
