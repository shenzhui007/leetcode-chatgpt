from collections import Counter


class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = 'AEIOUaeiou'
        counts = Counter(s)
        ordered = (v for v in vowels for _ in range(counts[v]))
        return ''.join(next(ordered) if c in vowels else c for c in s)
