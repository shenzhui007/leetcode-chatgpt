from collections import Counter


class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        def signature(word):
            return Counter((i % 2, ch) for i, ch in enumerate(word))

        return signature(s1) == signature(s2)
