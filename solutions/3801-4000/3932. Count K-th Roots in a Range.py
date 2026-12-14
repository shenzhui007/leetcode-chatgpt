class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        from bisect import bisect_left
        roots = range(r+2)
        power = lambda x: x**k
        return bisect_left(roots, r+1, key=power)-bisect_left(roots, l, key=power)
