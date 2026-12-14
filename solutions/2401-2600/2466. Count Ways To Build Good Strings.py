class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        mod = 10**9 + 7
        ways = [1] + [0] * high
        for length in range(1, high + 1):
            if length >= zero:
                ways[length] += ways[length - zero]
            if length >= one:
                ways[length] += ways[length - one]
            ways[length] %= mod
        return sum(ways[length] for length in range(low, high + 1)) % mod
