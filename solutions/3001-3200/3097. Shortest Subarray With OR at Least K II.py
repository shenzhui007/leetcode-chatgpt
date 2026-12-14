from typing import List


class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        best = len(nums) + 1
        previous = []
        for x in nums:
            if x >= k:
                return 1
            current = [(x, 1)]
            # In increasing length order, retain only the shortest suffix for each OR.
            for value, length in previous:
                value |= x
                if value >= k:
                    best = min(best, length + 1)
                    break
                if value != current[-1][0]:
                    current.append((value, length + 1))
            previous = current
        return best if best <= len(nums) else -1
