from typing import List


class Solution:
    def findMaxSum(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        from heapq import heappop, heappush
        n = len(nums1)
        order = sorted(range(n), key=nums1.__getitem__)
        ans = [0]*n
        heap = []
        total = j = 0
        for i in order:
            while nums1[order[j]] < nums1[i]:
                x = nums2[order[j]]
                total += x
                heappush(heap, x)
                if len(heap) > k:
                    total -= heappop(heap)
                j += 1
            ans[i] = total
        return ans
