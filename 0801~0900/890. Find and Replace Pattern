from typing import List


class Solution:
    def findAndReplacePattern(self, words: List[str], pattern: str) -> List[str]:
        def signature(word):
            first = {}
            return tuple(first.setdefault(char, len(first)) for char in word)

        target = signature(pattern)
        return [word for word in words if signature(word) == target]
