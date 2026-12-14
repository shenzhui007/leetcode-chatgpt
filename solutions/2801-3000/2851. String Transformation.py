class Solution:
    def numberOfWays(self, s: str, t: str, k: int) -> int:
        mod = 1_000_000_007
        n = len(s)
        doubled = s + s
        if t not in doubled:
            return 0

        # Shifts preserving s are multiples of the smallest positive such shift.
        period = doubled.find(s, 1)
        matches = n // period
        # The zero-shift count minus any other shift count is (-1)^k.
        difference = -1 if k % 2 else 1
        other = (pow(n - 1, k, mod) - difference) * pow(n, -1, mod) % mod
        return (matches * other + (difference if s == t else 0)) % mod
