from typing import List


class Solution:
    def maxCount(self, banned: List[int], n: int, maxSum: int) -> int:
        forbidden = set(banned)
        count = 0
        for x in range(1, n + 1):
            if x > maxSum:
                break
            if x not in forbidden:
                maxSum -= x
                count += 1
        return count
