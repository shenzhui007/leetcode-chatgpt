from typing import List


class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        return sum(word.startswith(words[i]) and word.endswith(words[i])
                   for j, word in enumerate(words) for i in range(j))
