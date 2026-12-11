class Solution:
    def numOfWays(self, n: int) -> int:
        mod = 10**9 + 7
        two_colors = three_colors = 6
        for _ in range(n - 1):
            two_colors, three_colors = (
                (3 * two_colors + 2 * three_colors) % mod,
                (2 * two_colors + 2 * three_colors) % mod,
            )
        return (two_colors + three_colors) % mod
