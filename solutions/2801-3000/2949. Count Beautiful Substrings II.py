class Solution:
    def beautifulSubstrings(self, s: str, k: int) -> int:
        # Balanced substrings need a vowel count divisible by this factor.
        factor = 1
        while factor * factor % k:
            factor += 1

        counts = {(0, 0): 1}
        balance = vowels = total = 0
        for ch in s:
            if ch in 'aeiou':
                balance += 1
                vowels += 1
            else:
                balance -= 1
            key = balance, vowels % factor
            total += counts.get(key, 0)
            counts[key] = counts.get(key, 0) + 1
        return total
