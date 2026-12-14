class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        v = sum(c in "aeiou" for c in s)
        other = sum(c.isalpha() for c in s)-v
        return v//other if other else 0
