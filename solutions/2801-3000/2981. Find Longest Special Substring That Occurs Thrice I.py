from collections import Counter


class Solution:
    def maximumLength(self, s: str) -> int:
        counts = Counter()
        best = -1
        for start, ch in enumerate(s):
            for end in range(start, len(s)):
                if s[end] != ch:
                    break
                length = end - start + 1
                counts[ch, length] += 1
                if counts[ch, length] == 3:
                    best = max(best, length)
        return best
