from typing import List


class Solution:
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)
        prime = [True]*n
        prime[:2] = [False, False]
        for i in range(2, n):
            if prime[i]:
                for j in range(i*i, n, i):
                    prime[j] = False
        return abs(sum(x if prime[i] else -x for i, x in enumerate(nums)))
