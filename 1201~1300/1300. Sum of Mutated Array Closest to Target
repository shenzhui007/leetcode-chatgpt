from typing import List


class Solution:
    def findBestValue(self, arr: List[int], target: int) -> int:
        def total(cap):
            return sum(min(value,cap) for value in arr)

        lo,hi=0,max(arr)
        while lo<hi:
            mid=(lo+hi)//2
            if total(mid)>=target:
                hi=mid
            else:
                lo=mid+1
        return lo-1 if lo and abs(total(lo-1)-target)<=abs(total(lo)-target) else lo
