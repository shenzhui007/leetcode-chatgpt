from typing import List


class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        count = [0] * 60
        answer = 0
        for duration in time:
            r = duration % 60
            answer += count[-r % 60]
            count[r] += 1
        return answer
