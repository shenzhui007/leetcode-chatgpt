class Solution:
    def smallestPalindrome(self, s: str) -> str:
        left = "".join(sorted(s[:len(s)//2]))
        return left + s[len(s)//2:(len(s)+1)//2] + left[::-1]
