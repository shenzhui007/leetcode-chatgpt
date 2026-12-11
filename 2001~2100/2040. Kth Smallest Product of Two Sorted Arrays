from typing import List
from bisect import bisect_left, bisect_right

class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        if len(nums1) > len(nums2):
            nums1,nums2 = nums2,nums1
        corners = [a*b for a in (nums1[0],nums1[-1]) for b in (nums2[0],nums2[-1])]
        lo,hi = min(corners),max(corners)
        n = len(nums2)
        while lo < hi:
            mid = (lo+hi)//2
            count = 0
            for a in nums1:
                if a > 0:
                    count += bisect_right(nums2,mid//a)
                elif a < 0:
                    count += n-bisect_left(nums2,-((-mid)//a))
                elif mid >= 0:
                    count += n
            if count >= k:
                hi = mid
            else:
                lo = mid+1
        return lo
