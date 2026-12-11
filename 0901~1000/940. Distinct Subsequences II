class Solution:
    def distinctSubseqII(self, s: str) -> int:
        mod = 10**9 + 7
        total = 1
        last = {}
        for char in s:
            previous = total
            total = (2 * total - last.get(char, 0)) % mod
            last[char] = previous
        return (total - 1) % mod
