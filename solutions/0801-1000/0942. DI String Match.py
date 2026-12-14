from typing import List


class Solution:
    def diStringMatch(self, s: str) -> List[int]:
        low, high = 0, len(s)
        order = []
        for char in s:
            if char == "I":
                order.append(low)
                low += 1
            else:
                order.append(high)
                high -= 1
        order.append(low)
        return order
