from typing import List


class Solution:
    def minLength(self, nums: List[int], k: int) -> int:
        from collections import Counter
        freq = Counter()
        left = total = 0
        ans = len(nums)+1
        for i, x in enumerate(nums):
            if not freq[x]:
                total += x
            freq[x] += 1
            while total >= k:
                ans = min(ans, i-left+1)
                y = nums[left]
                freq[y] -= 1
                if not freq[y]:
                    total -= y
                left += 1
        return ans if ans <= len(nums) else -1
