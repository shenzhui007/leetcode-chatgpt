from typing import List


class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        seen_a = seen_b = 0
        common = []
        for a, b in zip(A, B):
            seen_a |= 1 << a
            seen_b |= 1 << b
            common.append((seen_a & seen_b).bit_count())
        return common
