from typing import List


class Solution:
    def sumSubseqWidths(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        ordered = sorted(nums)
        answer, power = 0, 1
        for i, value in enumerate(ordered):
            answer = (answer + (value - ordered[-1 - i]) * power) % mod
            power = power * 2 % mod
        return answer
