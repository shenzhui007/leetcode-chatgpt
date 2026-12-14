class Solution:
    def countDistinct(self, n: int) -> int:
        s = str(n)
        ans = sum(9**i for i in range(1, len(s)))
        for i, c in enumerate(s):
            if c == "0":
                return ans
            ans += (int(c)-1)*9**(len(s)-i-1)
        return ans+1
