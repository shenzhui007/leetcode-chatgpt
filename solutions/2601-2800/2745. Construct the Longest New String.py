class Solution:
    def longestString(self, x: int, y: int, z: int) -> int:
        # AA and BB must alternate. All AB blocks can go between BB and AA.
        blocks = 2 * min(x, y) + (x != y) + z
        return 2 * blocks
