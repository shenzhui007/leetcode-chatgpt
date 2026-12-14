from collections import Counter

class Solution:
    def countAnagrams(self, s: str) -> int:
        mod = 10**9 + 7
        numerator = denominator = 1
        for word in s.split():
            counts = Counter()
            for i, char in enumerate(word, 1):
                counts[char] += 1
                numerator = numerator * i % mod
                denominator = denominator * counts[char] % mod
        return numerator * pow(denominator, -1, mod) % mod
