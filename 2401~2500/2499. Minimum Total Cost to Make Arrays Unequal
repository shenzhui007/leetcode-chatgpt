from collections import Counter
from typing import List

class Solution:
    def minimumTotalCost(self, nums1: List[int], nums2: List[int]) -> int:
        counts = Counter()
        chosen = cost = 0
        for i, (a, b) in enumerate(zip(nums1, nums2)):
            if a == b:
                chosen += 1
                cost += i
                counts[a] += 1

        if not counts:
            return 0
        majority, frequency = counts.most_common(1)[0]
        needed = 2 * frequency - chosen
        if needed <= 0:
            return cost
        for i, (a, b) in enumerate(zip(nums1, nums2)):
            if a != b and a != majority and b != majority:
                cost += i
                needed -= 1
                if needed == 0:
                    return cost
        return -1
