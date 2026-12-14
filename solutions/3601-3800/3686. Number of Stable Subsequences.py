from typing import List


class Solution:
    def countStableSubsequences(self, nums: List[int]) -> int:
        mod = 1000000007
        one = [0, 0]
        two = [0, 0]
        for x in nums:
            p = x%2
            two[p] = (two[p]+one[p])%mod
            one[p] = (one[p]+1+one[1-p]+two[1-p])%mod
        return (sum(one)+sum(two))%mod
