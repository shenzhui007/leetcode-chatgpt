from typing import List


class Solution:
    def checkArray(self, nums: List[int], k: int) -> bool:
        starts = [0] * k
        active = 0
        for i, x in enumerate(nums):
            # The operations that began k positions ago just expired.
            active -= starts[i % k]
            needed = x - active
            if needed < 0 or (needed > 0 and i + k > len(nums)):
                return False
            starts[i % k] = needed
            active += needed
        return True
