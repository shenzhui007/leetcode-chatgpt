from typing import List
from collections import Counter

class Solution:
    def countKDifference(self, nums: List[int], k: int) -> int:
        counts = Counter()
        answer = 0
        for x in nums:
            answer += counts[x-k]+counts[x+k]
            counts[x] += 1
        return answer
