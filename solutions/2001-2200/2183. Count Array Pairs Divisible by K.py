from collections import Counter
from math import gcd
from typing import List

class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        classes = Counter(gcd(value, k) for value in nums)
        answer = 0
        previous = []
        for divisor, count in classes.items():
            if divisor * divisor % k == 0:
                answer += count * (count - 1) // 2
            needed = k // divisor
            for other, other_count in previous:
                if other % needed == 0:
                    answer += count * other_count
            previous.append((divisor, count))
        return answer
