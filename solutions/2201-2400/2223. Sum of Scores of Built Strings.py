class Solution:
    def sumScores(self, s: str) -> int:
        length = len(s)
        matches = [0] * length
        left = right = 0
        for i in range(1, length):
            if i < right:
                matches[i] = min(right - i, matches[i - left])
            while i + matches[i] < length and s[matches[i]] == s[i + matches[i]]:
                matches[i] += 1
            if i + matches[i] > right:
                left, right = i, i + matches[i]
        return length + sum(matches)
