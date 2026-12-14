from typing import List


class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        def score(d):
            return sum(x % d == 0 for x in nums), -d

        return max(divisors, key=score)
