from typing import List


class Solution:
    def minOperations(self, nums: List[int], target: int) -> int:
        if sum(nums) < target:
            return -1
        counts = [0] * 32
        for x in nums:
            counts[x.bit_length() - 1] += 1

        operations = 0
        for i in range(target.bit_length()):
            if target & (1 << i):
                j = i
                while counts[j] == 0:
                    j += 1
                while j > i:
                    counts[j] -= 1
                    counts[j - 1] += 2
                    operations += 1
                    j -= 1
                counts[i] -= 1
            # Two unused pieces can jointly supply one unit of the next bit.
            counts[i + 1] += counts[i] // 2
        return operations
