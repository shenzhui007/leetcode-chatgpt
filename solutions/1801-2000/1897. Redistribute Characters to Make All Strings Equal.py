from collections import Counter
from typing import List

class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        counts = Counter(char for word in words for char in word)
        return all(count % len(words) == 0 for count in counts.values())
