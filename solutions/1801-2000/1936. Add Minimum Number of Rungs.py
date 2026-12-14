from typing import List

class Solution:
    def addRungs(self, rungs: List[int], dist: int) -> int:
        previous = answer = 0
        for height in rungs:
            answer += (height - previous - 1) // dist
            previous = height
        return answer
