from collections import defaultdict
from math import inf
from typing import List


class Solution:
    def minimizeConcatenatedLength(self, words: List[str]) -> int:
        first = words[0]
        dp = {(first[0], first[-1]): len(first)}
        for i in range(1, len(words)):
            word = words[i]
            a, b = word[0], word[-1]
            nxt = defaultdict(lambda: inf)
            for (left, right), length in dp.items():
                total = length + len(word)
                nxt[left, b] = min(nxt[left, b], total - (right == a))
                nxt[a, right] = min(nxt[a, right], total - (b == left))
            dp = nxt
        return min(dp.values())
