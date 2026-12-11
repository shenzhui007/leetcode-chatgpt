from string import ascii_uppercase

class Solution:
    def greatestLetter(self, s: str) -> str:
        letters = set(s)
        return next((char for char in reversed(ascii_uppercase)
                     if char in letters and char.lower() in letters), '')
