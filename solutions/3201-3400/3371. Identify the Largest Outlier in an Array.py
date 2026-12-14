from typing import List


class Solution:
    def getLargestOutlier(self, nums: List[int]) -> int:
        from collections import Counter
        freq = Counter(nums)
        total = sum(nums)
        return max(total-2*x for x in freq if freq[total-2*x] > (total == 3*x))
