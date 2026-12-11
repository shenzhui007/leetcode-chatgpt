from collections import Counter
from typing import List

class Solution:
    def mostFrequent(self, nums: List[int], key: int) -> int:
        counts = Counter(nums[i] for i in range(1, len(nums)) if nums[i - 1] == key)
        return max(counts, key=counts.__getitem__)
