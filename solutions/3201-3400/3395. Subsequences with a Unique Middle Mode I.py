from typing import List


class Solution:
    def subsequencesWithMiddleMode(self, nums: List[int]) -> int:
        from collections import Counter
        from math import comb
        left, right = Counter(), Counter(nums)
        ans = 0
        for i, x in enumerate(nums):
            right[x] -= 1
            j = len(nums)-1-i
            a, b = left[x], right[x]
            l, r = i-a, j-b
            ans += comb(i, 2)*comb(j, 2) - comb(l, 2)*comb(r, 2)
            for y in right:
                if y == x:
                    continue
                p, q = left[y], right[y]
                ans -= a * (l*comb(q, 2) + p*q*(r-q))
                ans -= b * (r*comb(p, 2) + p*q*(l-p))
            left[x] += 1
        return ans % 1000000007
