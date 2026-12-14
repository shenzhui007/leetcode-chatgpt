class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        exact = edited = 0
        for c in t:
            edited = max(edited+(s[edited] == c), exact+1)
            if edited == len(s):
                return True
            exact += s[exact] == c
        return False
