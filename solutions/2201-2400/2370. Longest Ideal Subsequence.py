class Solution:
    def longestIdealString(self, s: str, k: int) -> int:
        best = [0] * 26
        for char in s:
            index = ord(char) - ord('a')
            left = max(0, index - k)
            right = min(26, index + k + 1)
            best[index] = 1 + max(best[left:right])
        return max(best)
