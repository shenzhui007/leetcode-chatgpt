from typing import List

class Solution:
    def getDescentPeriods(self, prices: List[int]) -> int:
        answer = streak = 1
        for i in range(1, len(prices)):
            if prices[i - 1] - prices[i] == 1:
                streak += 1
            else:
                streak = 1
            answer += streak
        return answer
