from typing import List

class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        nums.sort()
        mid = n // 2
        if n % 2 == 0:
            nums[::2], nums[1::2] = nums[:mid][::-1], nums[mid:][::-1]
        else:
            nums[::2], nums[1::2] = nums[:mid+1][::-1], nums[mid+1:][::-1]
