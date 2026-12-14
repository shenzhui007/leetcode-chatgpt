from collections import Counter
from typing import List


class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        suffix = Counter(nums)
        prefix = set()
        result = []
        for x in nums:
            prefix.add(x)
            suffix[x] -= 1
            if suffix[x] == 0:
                del suffix[x]
            result.append(len(prefix) - len(suffix))
        return result
