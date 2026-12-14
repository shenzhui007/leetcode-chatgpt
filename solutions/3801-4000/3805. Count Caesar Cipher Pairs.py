from typing import List


class Solution:
    def countPairs(self, words: List[str]) -> int:
        from collections import Counter
        freq = Counter()
        ans = 0
        for w in words:
            key = bytes((ord(c)-ord(w[0]))%26 for c in w)
            ans += freq[key]
            freq[key] += 1
        return ans
