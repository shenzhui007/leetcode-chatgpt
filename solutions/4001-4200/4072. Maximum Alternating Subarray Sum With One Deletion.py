from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        odd = even = skip_odd = skip_even = ans = -10**18
        for x in nums:
            skip_odd, skip_even = max(odd, skip_even + x), max(even, skip_odd - x)
            odd, even = max(x, even + x), odd - x
            ans = max(ans, odd, even, skip_odd, skip_even)
        return ans
