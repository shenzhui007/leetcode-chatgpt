class Solution:
    def maximumXorProduct(self, a: int, b: int, n: int) -> int:
        left, right = (a >> n) << n, (b >> n) << n
        for i in range(n - 1, -1, -1):
            bit = 1 << i
            if (a ^ b) & bit:
                # A differing bit goes to the smaller partial factor.
                if left <= right:
                    left |= bit
                else:
                    right |= bit
            else:
                left |= bit
                right |= bit
        return left * right % 1_000_000_007
