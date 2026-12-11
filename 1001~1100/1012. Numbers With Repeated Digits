from math import perm


class Solution:
    def numDupDigitsAtMostN(self, n: int) -> int:
        digits = list(map(int, str(n)))
        d = len(digits)
        unique = sum(9 * perm(9, length-1) for length in range(1, d))
        used = set()
        for i, digit in enumerate(digits):
            for candidate in range(1 if i == 0 else 0, digit):
                if candidate not in used:
                    unique += perm(9-i, d-i-1)
            if digit in used:
                break
            used.add(digit)
        else:
            unique += 1
        return n - unique
