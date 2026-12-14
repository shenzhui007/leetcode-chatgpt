class Solution:
    def minMovesToCaptureTheQueen(self, a: int, b: int, c: int, d: int, e: int, f: int) -> int:
        if a == e and not (c == a and min(b, f) < d < max(b, f)):
            return 1
        if b == f and not (d == b and min(a, e) < c < max(a, e)):
            return 1
        between = min(c, e) < a < max(c, e)
        if c - d == e - f and not (between and a - b == c - d):
            return 1
        if c + d == e + f and not (between and a + b == c + d):
            return 1
        return 2
