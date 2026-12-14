from typing import List


class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        from itertools import permutations
        return len({(a, b, c) for a, b, c in permutations(digits, 3) if a and c%2 == 0})
