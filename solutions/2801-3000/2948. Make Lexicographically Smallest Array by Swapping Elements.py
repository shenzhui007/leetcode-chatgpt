from typing import List


class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        order = sorted(range(len(nums)), key=nums.__getitem__)
        result = [0] * len(nums)
        start = 0
        while start < len(nums):
            end = start + 1
            while end < len(nums) and nums[order[end]] - nums[order[end - 1]] <= limit:
                end += 1
            group = order[start:end]
            for dest, source in zip(sorted(group), group):
                result[dest] = nums[source]
            start = end
        return result
