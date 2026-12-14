from typing import List

class Solution:
    def maximumTastiness(self, price: List[int], k: int) -> int:
        ordered = sorted(price)

        def feasible(gap):
            selected = 1
            previous = ordered[0]
            for i in range(1, len(ordered)):
                if ordered[i] - previous >= gap:
                    selected += 1
                    previous = ordered[i]
                    if selected == k:
                        return True
            return False

        left, right = 0, (ordered[-1] - ordered[0]) // (k - 1) + 1
        while right - left > 1:
            middle = (left + right) // 2
            if feasible(middle):
                left = middle
            else:
                right = middle
        return left
