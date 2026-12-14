from typing import List


class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        order = sorted(nums, key=lambda x: (sum(map(int, str(x))), x))
        pos = {v: i for i, v in enumerate(nums)}
        ans = 0
        for i, x in enumerate(order):
            if x != nums[i]:
                j = pos[x]
                nums[j] = nums[i]
                pos[nums[j]] = j
                nums[i] = x
                ans += 1
        return ans
