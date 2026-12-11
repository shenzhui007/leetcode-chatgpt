from math import gcd
from typing import List

class Solution:
    def subarrayGCD(self, nums: List[int], k: int) -> int:
        suffix_counts = {}
        answer = 0
        for value in nums:
            if value % k:
                suffix_counts.clear()
                continue
            current = {value: 1}
            for previous, count in suffix_counts.items():
                common = gcd(value, previous)
                current[common] = current.get(common, 0) + count
            answer += current.get(k, 0)
            suffix_counts = current
        return answer
