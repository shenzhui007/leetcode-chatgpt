from string import ascii_lowercase


class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        return sum(0 <= word.rfind(ch) < word.find(ch.upper()) for ch in ascii_lowercase)
