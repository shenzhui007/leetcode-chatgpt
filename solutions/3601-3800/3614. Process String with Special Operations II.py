class Solution:
    def processStr(self, s: str, k: int) -> str:
        sizes = [0]
        for c in s:
            n = sizes[-1]
            if c == "*":
                n = max(0, n-1)
            elif c == "#":
                n *= 2
            elif c != "%":
                n += 1
            sizes.append(n)
        if k >= sizes[-1]:
            return "."
        for i in range(len(s)-1, -1, -1):
            c, n = s[i], sizes[i]
            if c == "%":
                k = n-1-k
            elif c == "#":
                k %= n
            elif c != "*" and k == n:
                return c
        return "."
