from typing import List

class Solution:
    def sumOfThree(self, num: int) -> List[int]:
        middle, remainder = divmod(num, 3)
        if remainder:
            return []
        return [middle - 1, middle, middle + 1]
