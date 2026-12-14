class Solution:
    def alternateDigitSum(self, n: int) -> int:
        total = 0
        while n:
            n, digit = divmod(n, 10)
            # Prepending a digit flips every sign in the previous suffix.
            total = digit - total
        return total
