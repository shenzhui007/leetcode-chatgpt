from typing import List


class Solution:
    def sumDecoded(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        ans = 0
        for x in nums:
            digits, width = divmod(x, 10)
            s = str(digits)
            ans += pow(int(s[:width]), int(s[width:]), mod)
        return ans % mod
