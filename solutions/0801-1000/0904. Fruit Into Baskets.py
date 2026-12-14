from collections import Counter
from typing import List


class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        count = Counter()
        left = best = 0
        for right, fruit in enumerate(fruits):
            count[fruit] += 1
            while len(count) > 2:
                old = fruits[left]
                count[old] -= 1
                if count[old] == 0:
                    del count[old]
                left += 1
            best = max(best, right - left + 1)
        return best
