from typing import List

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n #to handle the case when k > len(nums)
        nums[:] = nums[n-k:] + nums[:n-k]
