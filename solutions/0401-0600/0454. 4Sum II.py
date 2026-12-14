from typing import List

class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        sums_ab = {}
        for a in nums1:
            for b in nums2:
                if a+b in sums_ab:
                    sums_ab[a+b] += 1
                else:
                    sums_ab[a+b] = 1
        count = 0
        for c in nums3:
            for d in nums4:
                if -c-d in sums_ab:
                    count += sums_ab[-c-d]
        return count
