from collections import Counter
from typing import List

class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        counts = Counter(value % k for value in arr)
        for remainder, count in counts.items():
            complement = (-remainder) % k
            if remainder == complement:
                if count % 2:
                    return False
            elif counts[complement] != count:
                return False
        return True
