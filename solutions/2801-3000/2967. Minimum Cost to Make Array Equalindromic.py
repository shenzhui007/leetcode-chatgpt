from typing import List


class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        median = str(sorted(nums)[len(nums) // 2])
        digits = len(median)
        width = (digits + 1) // 2
        prefix = int(median[:width])
        targets = {10**(digits - 1) - 1, 10**digits + 1}
        for head in (prefix - 1, prefix, prefix + 1):
            left = str(head)
            if len(left) == width:
                mirror = left[:-1] if digits % 2 else left
                targets.add(int(left + mirror[::-1]))
        return min(sum(abs(x - p) for x in nums) for p in targets if p > 0)
