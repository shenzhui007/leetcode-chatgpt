from typing import List

class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        width = len(cardPoints) - k
        window = sum(cardPoints[i] for i in range(width))
        smallest = window
        for right in range(width, len(cardPoints)):
            window += cardPoints[right] - cardPoints[right - width]
            smallest = min(smallest, window)
        return sum(cardPoints) - smallest
