from typing import List

class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        delta = [0] * 101
        for birth, death in logs:
            delta[birth - 1950] += 1
            delta[death - 1950] -= 1
        current = best = 0
        answer = 1950
        for i, change in enumerate(delta):
            current += change
            if current > best:
                best, answer = current, 1950 + i
        return answer
