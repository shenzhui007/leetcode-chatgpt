from typing import List


class Solution:
    def validStrings(self, n: int) -> List[str]:
        words = [""]
        for _ in range(n):
            words = [w + c for w in words for c in "01" if c == "1" or not w.endswith("0")]
        return words
