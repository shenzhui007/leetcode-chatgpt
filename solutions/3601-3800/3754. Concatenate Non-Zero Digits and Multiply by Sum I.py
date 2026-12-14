class Solution:
    def sumAndMultiply(self, n: int) -> int:
        s = str(n).replace("0", "")
        return int(s or "0")*sum(map(int, s))
