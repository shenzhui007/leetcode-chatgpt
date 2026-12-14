from typing import List

class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        letters = set(allowed)
        return sum(all(char in letters for char in word) for word in words)
