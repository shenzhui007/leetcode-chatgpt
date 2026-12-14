from typing import List


class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        n = len(s)
        extra = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            extra[i] = 1 + extra[i + 1]
            for word in dictionary:
                if s.startswith(word, i):
                    extra[i] = min(extra[i], extra[i + len(word)])
        return extra[0]
