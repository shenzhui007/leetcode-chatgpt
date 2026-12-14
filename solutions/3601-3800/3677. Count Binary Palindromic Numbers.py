class Solution:
    def countBinaryPalindromes(self, n: int) -> int:
        if not n:
            return 1
        s = bin(n)[2:]
        m = len(s)
        ans = 1+sum(1 << ((i-1)//2) for i in range(1, m))
        half = s[:(m+1)//2]
        ans += int(half, 2)-(1 << (len(half)-1))
        return ans+int(half+half[:m//2][::-1] <= s)
