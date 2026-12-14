from collections import Counter
from typing import List


class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        edges = {}
        endings = Counter()
        pairs = 0
        for word in words:
            node = 0
            for left, right in zip(word, reversed(word)):
                node = edges.setdefault((node, left, right), len(edges) + 1)
                pairs += endings[node]
            endings[node] += 1
        return pairs
