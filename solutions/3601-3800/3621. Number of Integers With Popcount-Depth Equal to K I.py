class Solution:
    def popcountDepth(self, n: int, k: int) -> int:
        from math import comb
        if k == 0:
            return 1
        ans = 0
        for ones in range(1, n.bit_length()+1):
            d, x = 1, ones
            while x > 1:
                x = x.bit_count()
                d += 1
            if d != k:
                continue
            left = ones
            for j in reversed(range(n.bit_length())):
                if n >> j & 1:
                    ans += comb(j, left)
                    left -= 1
                    if left < 0:
                        break
            ans += left == 0
        return ans-int(k == 1)
