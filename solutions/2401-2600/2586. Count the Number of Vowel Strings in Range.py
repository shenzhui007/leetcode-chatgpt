from typing import List


class Solution:
    def vowelStrings(self, words: List[str], left: int, right: int) -> int:
        vowels = "aeiou"
        return sum(words[i][0] in vowels and words[i][-1] in vowels
                   for i in range(left, right + 1))
