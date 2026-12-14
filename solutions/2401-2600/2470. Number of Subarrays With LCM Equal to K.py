from math import lcm
from typing import List

class Solution:
    def subarrayLCM(self, nums: List[int], k: int) -> int:
        suffix_counts = {}
        answer = 0
        for value in nums:
            if k % value:
                suffix_counts.clear()
                continue
            current = {value: 1}
            for previous, count in suffix_counts.items():
                multiple = lcm(value, previous)
                current[multiple] = current.get(multiple, 0) + count
            answer += current.get(k, 0)
            suffix_counts = current
        return answer
