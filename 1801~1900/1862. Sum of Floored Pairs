from collections import Counter
from typing import List

class Solution:
    def sumOfFlooredPairs(self, nums: List[int]) -> int:
        maximum = max(nums)
        counts = Counter(nums)
        prefix = [0] * (maximum + 1)
        for value in range(1, maximum + 1):
            prefix[value] = prefix[value - 1] + counts.get(value, 0)
        answer = 0
        for divisor, frequency in counts.items():
            subtotal = 0
            for start in range(divisor, maximum + 1, divisor):
                end = min(maximum, start + divisor - 1)
                subtotal += (start // divisor) * (prefix[end] - prefix[start - 1])
            answer += frequency * subtotal
        return answer % (10**9 + 7)
