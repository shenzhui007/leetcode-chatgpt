from typing import List


class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = "aeiou"
        prefix = [0]
        for word in words:
            matches = word[0] in vowels and word[-1] in vowels
            prefix.append(prefix[-1] + matches)
        return [prefix[right + 1] - prefix[left] for left, right in queries]
