from math import gcd
from typing import List


class Solution:
    def countBeautifulPairs(self, nums: List[int]) -> int:
        counts = [0] * 10
        pairs = 0
        for x in nums:
            for digit in range(1, 10):
                if gcd(digit, x % 10) == 1:
                    pairs += counts[digit]
            counts[int(str(x)[0])] += 1
        return pairs
