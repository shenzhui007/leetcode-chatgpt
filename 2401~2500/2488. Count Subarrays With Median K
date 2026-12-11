from collections import Counter
from typing import List

class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        middle = nums.index(k)
        left = Counter({0: 1})
        balance = 0
        for i in range(middle - 1, -1, -1):
            balance += 1 if nums[i] > k else -1
            left[balance] += 1

        answer = left[0] + left[1]
        balance = 0
        for i in range(middle + 1, len(nums)):
            balance += 1 if nums[i] > k else -1
            answer += left[-balance] + left[1 - balance]
        return answer
