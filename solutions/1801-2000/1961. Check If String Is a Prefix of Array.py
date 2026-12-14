from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0
        for word in words:
            if not s.startswith(word, i):
                return False
            i += len(word)
            if i == len(s):
                return True
        return False
