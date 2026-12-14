from collections import Counter

class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        first, second = Counter(word1), Counter(word2)
        return all(abs(first[char] - second[char]) <= 3 for char in first.keys() | second.keys())
