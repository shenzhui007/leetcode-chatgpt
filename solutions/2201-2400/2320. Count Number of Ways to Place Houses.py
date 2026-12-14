class Solution:
    def countHousePlacements(self, n: int) -> int:
        mod = 10**9 + 7
        empty, placed = 1, 0
        for _ in range(n):
            empty, placed = (empty + placed) % mod, empty
        return (empty + placed)**2 % mod
