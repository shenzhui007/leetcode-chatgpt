from collections import Counter
from typing import List

class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        counts = Counter()
        pairs = answer = left = 0
        for value in nums:
            pairs += counts[value]
            counts[value] += 1
            while pairs >= k:
                removed = nums[left]
                counts[removed] -= 1
                pairs -= counts[removed]
                left += 1
            answer += left
        return answer
