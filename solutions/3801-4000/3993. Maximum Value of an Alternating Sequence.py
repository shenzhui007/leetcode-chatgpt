class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
        return s if n == 1 else s+1+(n//2)*(m-1)
