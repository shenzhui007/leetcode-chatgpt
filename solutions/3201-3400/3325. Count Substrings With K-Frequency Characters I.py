class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        from collections import Counter
        counts = Counter()
        left = total = 0
        for c in s:
            counts[c] += 1
            while counts[c] >= k:
                counts[s[left]] -= 1
                left += 1
            total += left
        return total
