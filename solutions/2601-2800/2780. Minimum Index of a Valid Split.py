from typing import List


class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        balance = 0
        for x in nums:
            if balance == 0:
                candidate = x
            balance += 1 if x == candidate else -1

        right = nums.count(candidate)
        left = 0
        n = len(nums)
        for i in range(n - 1):
            if nums[i] == candidate:
                left += 1
                right -= 1
            if 2 * left > i + 1 and 2 * right > n - i - 1:
                return i
        return -1
