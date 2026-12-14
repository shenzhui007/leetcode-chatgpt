from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        replacements = defaultdict(set)
        for original, replacement in mappings:
            replacements[original].add(replacement)

        masks = defaultdict(int)
        for i, char in enumerate(sub):
            bit = 1 << i
            masks[char] |= bit
            for alternative in replacements.get(char, ()):
                masks[alternative] |= bit

        complete = 1 << (len(sub) - 1)
        matches = 0
        for char in s:
            matches = ((matches << 1) | 1) & masks.get(char, 0)
            if matches & complete:
                return True
        return False
