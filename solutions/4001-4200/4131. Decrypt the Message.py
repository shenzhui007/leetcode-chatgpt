class Solution:
    def decryptMessage(self, s: str) -> str:
        ans = []
        for token in s.split():
            word, key = token.split("#")
            shift = int(key) % 26
            ans.append("".join(chr(97 + (ord(c) - 97 - shift) % 26) for c in word))
        return " ".join(ans)
