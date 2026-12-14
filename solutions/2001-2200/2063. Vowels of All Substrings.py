class Solution:
    def countVowels(self, word: str) -> int:
        length = len(word)
        return sum((i + 1) * (length - i) for i, char in enumerate(word) if char in 'aeiou')
