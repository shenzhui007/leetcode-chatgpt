from collections import Counter

class Solution:
    def makeStringSorted(self, s: str) -> int:
        mod = 10**9 + 7
        n = len(s)
        factorial = [1] * (n + 1)
        for i in range(1, n + 1):
            factorial[i] = factorial[i - 1] * i % mod
        counts = Counter(s)
        denominator = 1
        for count in counts.values():
            denominator = denominator * factorial[count] % mod
        inverse = pow(denominator, mod - 2, mod)
        answer = 0
        for i, char in enumerate(s):
            smaller = sum(counts[chr(c)] for c in range(97, ord(char)))
            answer = (answer + smaller * factorial[n - i - 1] * inverse) % mod
            inverse = inverse * counts[char] % mod
            counts[char] -= 1
        return answer
