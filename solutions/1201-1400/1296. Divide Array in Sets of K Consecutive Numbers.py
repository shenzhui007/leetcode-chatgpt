from collections import Counter
from typing import List


class Solution:
    def isPossibleDivide(self, nums: List[int], k: int) -> bool:
        if len(nums)%k:
            return False
        count=Counter(nums)
        for value in sorted(count):
            copies=count[value]
            if copies<=0:
                continue
            for nxt in range(value,value+k):
                if count[nxt]<copies:
                    return False
                count[nxt]-=copies
        return True
