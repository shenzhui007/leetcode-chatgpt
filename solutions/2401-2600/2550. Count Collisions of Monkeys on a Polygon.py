class Solution:
    def monkeyMove(self, n: int) -> int:
        mod = 1_000_000_007
        # Only the two uniform directions avoid every collision.
        return (pow(2, n, mod) - 2) % mod
