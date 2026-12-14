from typing import List


class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        from collections import Counter
        return [x for x, count in Counter(nums).items() if count == 2]
