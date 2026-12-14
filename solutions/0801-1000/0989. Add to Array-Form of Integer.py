from typing import List


class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        i = len(num) - 1
        result = []
        while i >= 0 or k:
            if i >= 0:
                k += num[i]
                i -= 1
            k, digit = divmod(k, 10)
            result.append(digit)
        return result[::-1]
