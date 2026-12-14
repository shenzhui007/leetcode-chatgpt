from collections import Counter
from typing import List

class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        first, second = Counter(words1), Counter(words2)
        return sum(count == second[word] == 1 for word, count in first.items())
