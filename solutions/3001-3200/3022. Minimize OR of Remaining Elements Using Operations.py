from typing import List


class Solution:
    def minOrAfterOperations(self, nums: List[int], k: int) -> int:
        cleared = answer = 0
        for bit in reversed(range(max(nums).bit_length())):
            mask = cleared | (1 << bit)
            pending = mask
            merges = 0
            for value in nums:
                pending &= value
                if pending == 0:
                    # Close a group as soon as all requested bits disappear.
                    pending = mask
                else:
                    merges += 1
                    if merges > k:
                        break
            if merges <= k:
                cleared = mask
            else:
                answer |= 1 << bit
        return answer
