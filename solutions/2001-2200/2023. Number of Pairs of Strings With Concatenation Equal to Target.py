from typing import List
from collections import Counter

class Solution:
    def numOfPairs(self, nums: List[str], target: str) -> int:
        counts = Counter(nums)
        answer = 0
        for i in range(1,len(target)):
            a,b = target[:i],target[i:]
            answer += counts[a]*(counts[b]-(a == b))
        return answer
