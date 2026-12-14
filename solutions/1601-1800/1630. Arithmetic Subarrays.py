from typing import List

class Solution:
    def checkArithmeticSubarrays(self, nums: List[int], l: List[int], r: List[int]) -> List[bool]:
        def arithmetic(values):
            low, high = min(values), max(values)
            step, remainder = divmod(high - low, len(values) - 1)
            if remainder:
                return False
            if step == 0:
                return True
            present = set(values)
            return all(value in present for value in range(low, high + 1, step))

        return [arithmetic(nums[left:right + 1]) for left, right in zip(l, r)]
