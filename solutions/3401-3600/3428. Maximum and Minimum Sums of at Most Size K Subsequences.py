from typing import List


class Solution:
    def minMaxSums(self, nums: List[int], k: int) -> int:
        nums.sort()
        mod = 1000000007
        ways = 1
        ans = 0
        choose = int(k == 1)
        for i, x in enumerate(nums):
            ans += ways * (x + nums[-1-i])
            ways = (2*ways - choose) % mod
            if i+1 == k-1:
                choose = 1
            elif i+1 >= k:
                choose = choose * (i+1) * pow(i+2-k, -1, mod) % mod
        return ans % mod
