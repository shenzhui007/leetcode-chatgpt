from collections import Counter
from typing import List


class Solution:
    def canReorderDoubled(self, arr: List[int]) -> bool:
        count = Counter(arr)
        if count[0] % 2:
            return False
        count[0] = 0
        for value in sorted(count, key=abs):
            needed = count[value]
            if needed == 0:
                continue
            if count[2 * value] < needed:
                return False
            count[2 * value] -= needed
        return True
