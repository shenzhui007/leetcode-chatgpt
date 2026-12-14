from typing import List


class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        return sum(int(max(digits) * len(digits)) for digits in map(str, nums))
