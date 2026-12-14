from collections import Counter
from typing import List


class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        available=Counter(chars)
        return sum(len(word) for word in words if not Counter(word)-available)
