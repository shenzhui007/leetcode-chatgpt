from typing import List

class Solution:
    def oddString(self, words: List[str]) -> str:
        def differences(word):
            return tuple(ord(word[i]) - ord(word[i - 1]) for i in range(1, len(word)))

        first = differences(words[0])
        second = differences(words[1])
        if first != second:
            return words[0] if differences(words[2]) == second else words[1]
        return next(word for word in words[2:] if differences(word) != first)
