from typing import List


class Solution:
    def getLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        return [word for i, word in enumerate(words) if i == 0 or groups[i] != groups[i - 1]]
