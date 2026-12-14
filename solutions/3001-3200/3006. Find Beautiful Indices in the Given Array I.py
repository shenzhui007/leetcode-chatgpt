from typing import List


class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        matches = [j for j in range(len(s)) if s.startswith(b, j)]
        result = []
        pos = 0
        for i in range(len(s)):
            if not s.startswith(a, i):
                continue
            while pos < len(matches) and matches[pos] < i - k:
                pos += 1
            if pos < len(matches) and matches[pos] <= i + k:
                result.append(i)
        return result
