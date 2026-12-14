from typing import List


class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int], k: int) -> int:
        if k == 0:
            return 0 if nums1 == nums2 else -1

        balance = moves = 0
        for current, target in zip(nums1, nums2):
            units, remainder = divmod(current - target, k)
            if remainder:
                return -1
            balance += units
            if units > 0:
                moves += units
        return moves if balance == 0 else -1
