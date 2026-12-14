class Solution:
    def sortVowels(self, s: str) -> str:
        from collections import Counter
        freq = Counter(c for c in s if c in "aeiou")
        vowels = (c for c, n in freq.most_common() for _ in range(n))
        return "".join(next(vowels) if c in freq else c for c in s)
