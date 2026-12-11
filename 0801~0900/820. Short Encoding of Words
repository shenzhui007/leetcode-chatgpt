from typing import List


class Solution:
    def minimumLengthEncoding(self, words: List[str]) -> int:
        unique = set(words)
        needed = unique.copy()
        for word in unique:
            # Every proper suffix shares this word's encoding.
            for i in range(1, len(word)):
                needed.discard(word[i:])
        return sum(len(word) + 1 for word in needed)
