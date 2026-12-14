class Solution:
    def countRotations(self, s: str, k: int) -> int:
        equal = sum(x == s[i - 1] for i, x in enumerate(s))
        if equal == k:
            return len(s) - equal
        return equal if equal == k + 1 else 0
