from collections import Counter


class Solution:
    def lastNonEmptyString(self, s: str) -> str:
        counts = Counter(s)
        rounds = max(counts.values())
        result = []
        for ch in reversed(s):
            if counts[ch] == rounds:
                result.append(ch)
                counts[ch] = 0
        return "".join(reversed(result))
