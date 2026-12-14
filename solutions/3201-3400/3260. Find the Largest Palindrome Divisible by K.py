class Solution:
    def largestPalindrome(self, n: int, k: int) -> str:
        if k in (1, 3, 9):
            return "9" * n
        if k == 5:
            return "5" if n == 1 else "5" + "9" * (n - 2) + "5"
        if k in (2, 4, 8):
            width = k.bit_length() - 1
            if n <= 2 * width:
                return "8" * n
            return "8" * width + "9" * (n - 2 * width) + "8" * width
        if k == 6 and n <= 2:
            return "6" * n
        digits = ["9"] * n
        if k == 6:
            digits[0] = digits[-1] = "8"
        mid = n // 2
        for d in "9876543210":
            digits[mid] = digits[n - 1 - mid] = d
            rem = 0
            for ch in digits:
                rem = (10 * rem + int(ch)) % k
            if rem == 0:
                return "".join(digits)
