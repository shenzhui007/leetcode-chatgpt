from typing import List

class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        parts = []
        start = 0
        for stop in spaces:
            parts.append(s[start:stop])
            start = stop
        parts.append(s[start:])
        return ' '.join(parts)
