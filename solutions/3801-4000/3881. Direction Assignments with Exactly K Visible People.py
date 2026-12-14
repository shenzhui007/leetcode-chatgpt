class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        from math import comb
        return 2*comb(n-1, k)%1000000007
