class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        doubled = s + s
        mismatches = 0
        best = n
        for i, char in enumerate(doubled):
            mismatches += int(char) != i % 2
            if i >= n:
                mismatches -= int(doubled[i - n]) != (i - n) % 2
            if i >= n - 1:
                best = min(best, mismatches, n - mismatches)
        return best
