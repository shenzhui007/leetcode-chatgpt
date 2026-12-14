from typing import List


class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        longest = {}
        for x in sorted(nums):
            # Extend with x + 1 before updating x, so this element is used once.
            longest[x + 1] = longest.get(x, 0) + 1
            longest[x] = longest.get(x - 1, 0) + 1
        return max(longest.values())
