class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        def unrestricted(total):
            if total < 0:
                return 0
            return (total + 1) * (total + 2) // 2

        excess = limit + 1
        return (unrestricted(n) - 3 * unrestricted(n - excess)
                + 3 * unrestricted(n - 2 * excess) - unrestricted(n - 3 * excess))
