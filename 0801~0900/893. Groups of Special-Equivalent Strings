from typing import List


class Solution:
    def numSpecialEquivGroups(self, words: List[str]) -> int:
        signatures = {(tuple(sorted(word[::2])), tuple(sorted(word[1::2]))) for word in words}
        return len(signatures)
