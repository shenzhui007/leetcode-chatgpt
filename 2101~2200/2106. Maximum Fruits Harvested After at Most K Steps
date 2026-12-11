from typing import List

class Solution:
    def maxTotalFruits(self, fruits: List[List[int]], startPos: int, k: int) -> int:
        left = collected = best = 0
        for right, (position, amount) in enumerate(fruits):
            collected += amount
            right_distance = max(0, position - startPos)
            while left <= right:
                left_distance = max(0, startPos - fruits[left][0])
                needed = left_distance + right_distance + min(left_distance, right_distance)
                if needed <= k:
                    break
                collected -= fruits[left][1]
                left += 1
            best = max(best, collected)
        return best
