from typing import List
from collections import Counter

class Solution:
    def twoOutOfThree(self, nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
        counts = Counter()
        for nums in (nums1,nums2,nums3):
            counts.update(set(nums))
        return [x for x,n in counts.items() if n >= 2]
