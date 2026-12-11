from collections import deque
from typing import List

class Solution:
    def maximumRobots(self, chargeTimes: List[int], runningCosts: List[int], budget: int) -> int:
        maxima = deque()
        left = running = best = 0
        for right, charge in enumerate(chargeTimes):
            running += runningCosts[right]
            while maxima and chargeTimes[maxima[-1]] <= charge:
                maxima.pop()
            maxima.append(right)

            while maxima and chargeTimes[maxima[0]] + (right - left + 1) * running > budget:
                if maxima[0] == left:
                    maxima.popleft()
                running -= runningCosts[left]
                left += 1
            best = max(best, right - left + 1)
        return best
