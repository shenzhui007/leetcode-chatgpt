from typing import List


class Solution:
    def subarrayBitwiseORs(self, arr: List[int]) -> int:
        ending = set()
        answer = set()
        for value in arr:
            ending = {value} | {previous | value for previous in ending}
            answer.update(ending)
        return len(answer)
