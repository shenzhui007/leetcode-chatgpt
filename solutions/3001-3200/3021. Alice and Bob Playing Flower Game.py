class Solution:
    def flowerGame(self, n: int, m: int) -> int:
        # Alice takes the last flower exactly when the lane sizes differ in parity.
        return n * m // 2
