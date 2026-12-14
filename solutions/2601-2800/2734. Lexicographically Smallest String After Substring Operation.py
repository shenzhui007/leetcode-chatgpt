class Solution:
    def smallestString(self, s: str) -> str:
        chars = list(s)
        i = 0
        while i < len(s) and chars[i] == "a":
            i += 1
        if i == len(s):
            chars[-1] = "z"
        while i < len(s) and chars[i] != "a":
            chars[i] = chr(ord(chars[i]) - 1)
            i += 1
        return "".join(chars)
