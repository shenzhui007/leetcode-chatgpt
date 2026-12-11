class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        def number(word):
            value = 0
            for char in word:
                value = value * 10 + ord(char) - 97
            return value
        return number(firstWord) + number(secondWord) == number(targetWord)
