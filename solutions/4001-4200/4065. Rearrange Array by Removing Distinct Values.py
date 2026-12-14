from typing import List


class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        from collections import Counter
        pairs = [(i, x) for x, count in Counter(nums).items() for i in range(count)]
        return [x for i, x in sorted(pairs)]
