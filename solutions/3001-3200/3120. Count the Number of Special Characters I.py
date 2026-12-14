from string import ascii_lowercase


class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        seen = set(word)
        return sum(ch in seen and ch.upper() in seen for ch in ascii_lowercase)
