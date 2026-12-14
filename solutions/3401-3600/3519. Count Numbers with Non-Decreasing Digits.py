class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        from math import comb

        def count(x):
            digits = []
            while x > 0:
                x, d = divmod(x, b)
                digits.append(d)
            ans = low = 0
            while digits:
                d = digits.pop()
                remaining = len(digits)
                for first in range(low, d):
                    ans += comb(remaining+b-first-1, remaining)
                if d < low:
                    return ans
                low = d
            return ans+1

        return (count(int(r))-count(int(l)-1)) % 1000000007
