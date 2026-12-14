class Solution:
    def countValidSubstrings(self, s: str) -> int:
        left = ans = 0
        for i in range(len(s)):
            if i >= 2 and s[i - 2:i + 1] == "abc":
                left = i - 1
            ans += i - left + 1
        return ans
