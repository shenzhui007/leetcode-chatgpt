from typing import List


class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        remaining = sum(apple)
        used = 0
        for size in sorted(capacity, reverse=True):
            remaining -= size
            used += 1
            if remaining <= 0:
                break
        return used
