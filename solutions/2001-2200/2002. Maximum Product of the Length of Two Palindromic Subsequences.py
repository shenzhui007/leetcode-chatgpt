class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        full = (1<<n)-1
        pal = [0]*(1<<n)
        for mask in range(1,1<<n):
            word = ''.join(s[i] for i in range(n) if mask>>i&1)
            if word == word[::-1]:
                pal[mask] = len(word)
        best = pal[:]
        for i in range(n):
            bit = 1<<i
            for mask in range(1<<n):
                if mask & bit:
                    best[mask] = max(best[mask],best[mask ^ bit])
        return max(pal[mask]*best[full ^ mask] for mask in range(1<<n))
