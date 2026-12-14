from typing import List


class Solution:
    def longestValidSubstring(self, word: str, forbidden: List[str]) -> int:
        banned = set(forbidden)
        limit = max(map(len, banned))
        left = best = 0
        for end in range(1, len(word) + 1):
            # The shortest forbidden suffix forces the largest shift.
            for start in range(end - 1, max(left, end - limit) - 1, -1):
                if word[start:end] in banned:
                    left = start + 1
                    break
            best = max(best, end - left)
        return best
