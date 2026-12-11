from bisect import bisect_left
from typing import List


class Solution:
    def atMostNGivenDigitSet(self, digits: List[str], n: int) -> int:
        bound = str(n)
        base = len(digits)
        answer = sum(base**length for length in range(1, len(bound)))
        for i, char in enumerate(bound):
            smaller = bisect_left(digits, char)
            answer += smaller * base**(len(bound) - i - 1)
            if smaller == base or digits[smaller] != char:
                return answer
        return answer + 1
