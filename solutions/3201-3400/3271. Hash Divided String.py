class Solution:
    def stringHash(self, s: str, k: int) -> str:
        result = []
        for i in range(0, len(s), k):
            value = sum(ord(c) - 97 for c in s[i:i+k])
            result.append(chr(97 + value % 26))
        return "".join(result)
