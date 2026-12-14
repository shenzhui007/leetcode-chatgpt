from typing import List
from collections import Counter

class Solution:
    def waysToPartition(self, nums: List[int], k: int) -> int:
        total = sum(nums)
        prefix = 0
        differences = []
        for x in nums[:-1]:
            prefix += x
            differences.append(2*prefix-total)
        left = Counter()
        right = Counter(differences)
        best = right[0]
        for i,x in enumerate(nums):
            delta = k-x
            best = max(best,left[delta]+right[-delta])
            if i < len(differences):
                d = differences[i]
                right[d] -= 1
                left[d] += 1
        return best
