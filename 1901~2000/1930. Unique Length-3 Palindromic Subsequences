class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        total = 0
        for char in set(s):
            left = s.find(char)
            right = s.rfind(char)
            if right - left >= 2:
                total += len(set(s[left + 1:right]))
        return total
