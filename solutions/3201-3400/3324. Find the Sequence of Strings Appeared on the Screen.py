from typing import List


class Solution:
    def stringSequence(self, target: str) -> List[str]:
        return [target[:i] + chr(c) for i, ch in enumerate(target) for c in range(97, ord(ch) + 1)]
