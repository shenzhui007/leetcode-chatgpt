from typing import List


class Solution:
    def minAdjacentSwaps(self, nums: List[int], a: int, b: int) -> int:
        mid = high = ans = 0
        for x in nums:
            if x < a:
                ans += mid+high
            elif x <= b:
                ans += high
                mid += 1
            else:
                high += 1
        return ans%1000000007
