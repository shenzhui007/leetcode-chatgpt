from typing import List

class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        smaller, larger = [], []
        equal = 0
        for value in nums:
            if value < pivot:
                smaller.append(value)
            elif value > pivot:
                larger.append(value)
            else:
                equal += 1
        return smaller + [pivot] * equal + larger
