class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        return "".join(min(a, b) for a, b in zip(s, reversed(s)))
