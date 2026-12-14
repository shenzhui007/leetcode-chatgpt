class Solution:
    def stringCount(self, n: int) -> int:
        mod = 10**9 + 7

        def at_least_two_e(size):
            none = pow(size - 1, n, mod)
            one = n * pow(size - 1, n - 1, mod)
            return (pow(size, n, mod) - none - one) % mod

        # Exclude strings missing l or t, correcting for those missing both.
        return (at_least_two_e(26) - 2 * at_least_two_e(25) + at_least_two_e(24)) % mod
