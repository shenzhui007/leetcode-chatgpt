class Solution:
    def maxProduct(self, n: int) -> int:
        a, b = sorted(map(int, str(n)))[-2:]
        return a*b
