class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        return next((i for i in range((len(s)+1)//2) if s[i] == s[-1-i]), -1)
