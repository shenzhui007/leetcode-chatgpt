from typing import List


class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        changes = [0] * (max(end for _, end in nums) + 2)
        for start, end in nums:
            changes[start] += 1
            changes[end + 1] -= 1
        active = points = 0
        for delta in changes:
            active += delta
            if active:
                points += 1
        return points
