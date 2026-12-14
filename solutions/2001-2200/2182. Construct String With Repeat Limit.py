from collections import Counter

class Solution:
    def repeatLimitedString(self, s: str, repeatLimit: int) -> str:
        remaining = Counter(s)
        letters = sorted(remaining, reverse=True)
        parts = []
        breaker = 1
        for i, letter in enumerate(letters):
            breaker = max(breaker, i + 1)
            while remaining[letter]:
                take = min(remaining[letter], repeatLimit)
                parts.append(letter * take)
                remaining[letter] -= take
                if not remaining[letter]:
                    break
                while breaker < len(letters) and not remaining[letters[breaker]]:
                    breaker += 1
                if breaker == len(letters):
                    return ''.join(parts)
                alternate = letters[breaker]
                parts.append(alternate)
                remaining[alternate] -= 1
        return ''.join(parts)
