from collections import Counter
from typing import List


class Solution:
    def maxPalindromesAfterOperations(self, words: List[str]) -> int:
        counts = Counter(ch for word in words for ch in word)
        pairs = sum(freq // 2 for freq in counts.values())
        made = 0
        for length in sorted(map(len, words)):
            if pairs < length // 2:
                break
            pairs -= length // 2
            made += 1
        return made
