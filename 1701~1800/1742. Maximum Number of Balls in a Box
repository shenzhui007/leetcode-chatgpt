from collections import Counter

class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        counts = Counter(sum(map(int, str(value))) for value in range(lowLimit, highLimit + 1))
        return max(counts.values())
