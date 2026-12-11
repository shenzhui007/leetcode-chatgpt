from typing import List

class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        def mapped(value):
            result = 0
            for digit in str(value):
                result = result * 10 + mapping[int(digit)]
            return result

        return sorted(nums, key=mapped)
