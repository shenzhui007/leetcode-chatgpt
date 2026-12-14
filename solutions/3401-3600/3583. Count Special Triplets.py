from typing import List


class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        from collections import Counter
        left, right = Counter(), Counter(nums)
        ans = 0
        for x in nums:
            right[x] -= 1
            ans += left[2*x]*right[2*x]
            left[x] += 1
        return ans % 1000000007
