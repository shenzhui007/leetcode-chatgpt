from collections import Counter
from typing import List

class Solution:
    def similarPairs(self, words: List[str]) -> int:
        counts = Counter()
        answer = 0
        for word in words:
            letters = frozenset(word)
            answer += counts[letters]
            counts[letters] += 1
        return answer
