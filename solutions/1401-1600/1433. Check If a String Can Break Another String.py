class Solution:
    def checkIfCanBreak(self, s1: str, s2: str) -> bool:
        first = sorted(s1)
        second = sorted(s2)
        return (all(a >= b for a, b in zip(first, second))
                or all(a <= b for a, b in zip(first, second)))
