class Solution:
    def maxValue(self, n: str, x: int) -> str:
        digit = str(x)
        negative = n[0] == '-'
        for i in range(int(negative), len(n)):
            if (negative and n[i] > digit) or (not negative and n[i] < digit):
                return n[:i] + digit + n[i:]
        return n + digit
