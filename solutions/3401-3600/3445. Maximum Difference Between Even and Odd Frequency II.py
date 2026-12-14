class Solution:
    def maxDifference(self, s: str, k: int) -> int:
        from itertools import permutations
        ans = -len(s)
        for a, b in permutations(set(s), 2):
            best = [float("inf")]*4
            x = y = l = u = v = 0
            for r, c in enumerate(s, 1):
                x += c == a
                y += c == b
                while l <= r-k and y-v >= 2:
                    t = 2*(u%2) + v%2
                    best[t] = min(best[t], u-v)
                    u += s[l] == a
                    v += s[l] == b
                    l += 1
                ans = max(ans, x-y-best[2*(1-x%2)+y%2])
        return ans
