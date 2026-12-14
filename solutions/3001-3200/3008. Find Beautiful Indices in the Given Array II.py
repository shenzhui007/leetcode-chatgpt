from typing import List


class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        def matches(pattern):
            pi = [0] * len(pattern)
            j = 0
            for i in range(1, len(pattern)):
                while j and pattern[i] != pattern[j]:
                    j = pi[j - 1]
                if pattern[i] == pattern[j]:
                    j += 1
                pi[i] = j

            j = 0
            for i, ch in enumerate(s):
                while j and ch != pattern[j]:
                    j = pi[j - 1]
                if ch == pattern[j]:
                    j += 1
                if j == len(pattern):
                    yield i + 1 - j
                    j = pi[j - 1]

        result = []
        candidates = matches(b)
        pos = next(candidates, None)
        for i in matches(a):
            while pos is not None and pos < i - k:
                pos = next(candidates, None)
            if pos is None:
                break
            if pos <= i + k:
                result.append(i)
        return result
