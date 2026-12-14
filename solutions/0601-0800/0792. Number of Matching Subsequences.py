from bisect import bisect_right
from collections import Counter, defaultdict
from typing import List


class Solution:
    def numMatchingSubseq(self, s: str, words: List[str]) -> int:
        positions = defaultdict(list)
        for i, char in enumerate(s):
            positions[char].append(i)

        answer = 0
        # Check repeated words only once, but count every occurrence.
        for word, count in Counter(words).items():
            previous = -1
            for char in word:
                indices = positions[char]
                j = bisect_right(indices, previous)
                if j == len(indices):
                    break
                previous = indices[j]
            else:
                answer += count
        return answer
