from typing import List


class Solution:
    def sumDistance(self, nums: List[int], s: str, d: int) -> int:
        # Swapping identities at a collision lets each path continue straight.
        positions = sorted(x + (d if direction == "R" else -d)
                           for x, direction in zip(nums, s))
        prefix = total = 0
        for i, x in enumerate(positions):
            total += i * x - prefix
            prefix += x
        return total % 1_000_000_007
