from typing import List

class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return 0
        count = 0
        for i in range(n - 2):
            diff = nums[i+1] - nums[i]
            for j in range(i+2, n):
                if nums[j] - nums[j-1] == diff:
                    count += 1
                else:
                    break
        return count
