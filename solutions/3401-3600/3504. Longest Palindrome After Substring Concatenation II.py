class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        def starts(a):
            n = len(a)
            sizes = [0]*(n+1)
            for center in range(2*n-1):
                l, r = center//2, (center+1)//2
                while l >= 0 and r < n and a[l] == a[r]:
                    sizes[l] = max(sizes[l], r-l+1)
                    l -= 1
                    r += 1
            return sizes

        t = t[::-1]
        a, b = starts(s), starts(t)
        ans = max(max(a), max(b))
        dp = [0]*(len(t)+1)
        for i, x in enumerate(s, 1):
            for j in range(len(t), 0, -1):
                if x == t[j-1]:
                    dp[j] = dp[j-1]+1
                    ans = max(ans, 2*dp[j] + max(a[i], b[j]))
                else:
                    dp[j] = 0
        return ans
