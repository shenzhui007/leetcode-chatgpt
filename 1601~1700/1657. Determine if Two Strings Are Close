from collections import Counter

class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        a, b = Counter(word1), Counter(word2)
        return a.keys() == b.keys() and Counter(a.values()) == Counter(b.values())
