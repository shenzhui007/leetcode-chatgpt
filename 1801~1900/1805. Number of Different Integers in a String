import re

class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        return len({number.lstrip('0') or '0' for number in re.findall(r'[0-9]+', word)})
