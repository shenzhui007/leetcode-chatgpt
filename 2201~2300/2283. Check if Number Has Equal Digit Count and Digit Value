from collections import Counter

class Solution:
    def digitCount(self, num: str) -> bool:
        frequencies = Counter(num)
        return all(frequencies[str(i)] == int(digit) for i, digit in enumerate(num))
