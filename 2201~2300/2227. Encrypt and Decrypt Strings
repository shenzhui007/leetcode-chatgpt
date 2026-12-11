from collections import Counter
from typing import List

class Encrypter:
    def __init__(self, keys: List[str], values: List[str], dictionary: List[str]):
        self.replacements = dict(zip(keys, values))
        self.encoded = Counter()
        for word in dictionary:
            encoded = self.encrypt(word)
            if encoded:
                self.encoded[encoded] += 1

    def encrypt(self, word1: str) -> str:
        try:
            return ''.join(self.replacements[letter] for letter in word1)
        except KeyError:
            return ''

    def decrypt(self, word2: str) -> int:
        return self.encoded[word2]
