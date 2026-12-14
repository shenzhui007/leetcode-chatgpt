class Solution:
    def getSmallestString(self, s: str) -> str:
        for i in range(1, len(s)):
            a, b = s[i - 1], s[i]
            if a > b and ord(a) % 2 == ord(b) % 2:
                return s[:i - 1] + b + a + s[i + 1:]
        return s
