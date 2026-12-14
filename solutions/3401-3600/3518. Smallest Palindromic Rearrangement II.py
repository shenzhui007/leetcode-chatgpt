class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        from collections import Counter
        from math import comb
        counts = Counter(s[:len(s)//2])
        letters = sorted(counts)
        ways = 1
        n = 0
        for c in letters:
            n += counts[c]
            ways *= comb(n, counts[c])
        if ways < k:
            return ""
        left = []
        while n:
            for c in letters:
                block = ways*counts[c]//n
                if block < k:
                    k -= block
                else:
                    left.append(c)
                    counts[c] -= 1
                    ways = block
                    n -= 1
                    break
        half = "".join(left)
        return half + s[len(s)//2:(len(s)+1)//2] + half[::-1]
