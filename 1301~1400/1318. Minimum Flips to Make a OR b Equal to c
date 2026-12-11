class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        return (a&~c).bit_count()+(b&~c).bit_count()+(c&~(a|b)).bit_count()
