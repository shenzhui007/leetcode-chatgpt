from string import ascii_lowercase


class Solution:
    def smallestBeautifulString(self, s: str, k: int) -> str:
        alphabet = ascii_lowercase[:k]
        chars = list(s)

        def choose(i, lower):
            forbidden = chars[max(0, i - 2):i]
            for c in alphabet:
                if c > lower and c not in forbidden:
                    return c
            return None

        for i in range(len(s) - 1, -1, -1):
            larger = choose(i, chars[i])
            if larger is not None:
                chars[i] = larger
                for j in range(i + 1, len(s)):
                    chars[j] = choose(j, '')
                return ''.join(chars)
        return ''
