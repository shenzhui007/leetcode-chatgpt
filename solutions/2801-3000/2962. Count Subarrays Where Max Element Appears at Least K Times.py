from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        largest = max(nums)
        left = count = total = 0
        for value in nums:
            count += value == largest
            while count >= k:
                count -= nums[left] == largest
                left += 1
            total += left
        return total
