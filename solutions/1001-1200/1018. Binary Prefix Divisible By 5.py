from typing import List


class Solution:
    def prefixesDivBy5(self, nums: List[int]) -> List[bool]:
        residue = 0
        answer = []
        for bit in nums:
            residue = (2 * residue + bit) % 5
            answer.append(residue == 0)
        return answer
