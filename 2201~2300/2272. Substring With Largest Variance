class Solution:
    def largestVariance(self, s: str) -> int:
        letters = set(s)
        best = 0
        for major in letters:
            for minor in letters:
                if major == minor:
                    continue
                without_minor = 0
                with_minor = float('-inf')
                for char in s:
                    if char == major:
                        without_minor += 1
                        with_minor += 1
                    elif char == minor:
                        with_minor = max(with_minor, without_minor) - 1
                        without_minor = 0
                    if with_minor > best:
                        best = with_minor
        return best
