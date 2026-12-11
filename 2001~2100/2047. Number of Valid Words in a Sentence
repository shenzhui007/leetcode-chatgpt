import re

class Solution:
    def countValidWords(self, sentence: str) -> int:
        pattern = re.compile(r'(?:[a-z]+(?:-[a-z]+)?)?[!.,]?')
        return sum(pattern.fullmatch(word) is not None for word in sentence.split())
