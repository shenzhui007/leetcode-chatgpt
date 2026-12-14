from typing import List


class Solution:
    def minimumCost(self, nums: List[int], k: int) -> int:
        count = (sum(nums)-1)//k
        return count*(count+1)//2%1000000007
