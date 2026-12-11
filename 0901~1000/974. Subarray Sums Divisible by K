from collections import Counter
from typing import List


class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        count = Counter({0: 1})
        remainder = answer = 0
        for value in nums:
            remainder = (remainder + value) % k
            answer += count[remainder]
            count[remainder] += 1
        return answer
