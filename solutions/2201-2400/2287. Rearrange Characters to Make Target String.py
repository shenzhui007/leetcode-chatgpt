from collections import Counter

class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        available = Counter(s)
        return min(available[char] // required for char, required in Counter(target).items())
