class Solution:
    def primePalindrome(self, n: int) -> int:
        def is_prime(value):
            if value < 2:
                return False
            if value % 2 == 0:
                return value == 2
            if value % 3 == 0:
                return value == 3
            d = 5
            while d * d <= value:
                if value % d == 0 or value % (d + 2) == 0:
                    return False
                d += 6
            return True

        for prime in (2, 3, 5, 7, 11):
            if n <= prime:
                return prime

        # Every even-length palindrome is divisible by 11.
        digits = len(str(n))
        half = 10**(digits // 2) if digits % 2 == 0 else int(str(n)[:(digits + 1) // 2])
        while True:
            s = str(half)
            palindrome = int(s + s[-2::-1])
            if palindrome >= n and is_prime(palindrome):
                return palindrome
            half += 1
