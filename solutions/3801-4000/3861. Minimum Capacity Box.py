from typing import List


class Solution:
    def minimumIndex(self, capacity: List[int], itemSize: int) -> int:
        return min((i for i, x in enumerate(capacity) if x >= itemSize), key=capacity.__getitem__, default=-1)
