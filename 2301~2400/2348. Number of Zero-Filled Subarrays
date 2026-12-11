from typing import List

class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        run = answer = 0
        for value in nums:
            run = run + 1 if value == 0 else 0
            answer += run
        return answer
