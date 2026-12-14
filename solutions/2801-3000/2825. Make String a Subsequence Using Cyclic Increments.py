class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        matched = 0
        for ch in str1:
            if (ord(str2[matched]) - ord(ch)) % 26 <= 1:
                matched += 1
                if matched == len(str2):
                    return True
        return False
