class Solution:
    def isPalindromic(self, s: str) -> bool:
        bits = "".join(format(ord(c), "08b") for c in s)
        return bits == bits[::-1]
