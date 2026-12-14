class Solution:
    def countGoodIntegers(self, n: int, k: int) -> int:
        from math import factorial
        half = (n + 1) // 2
        seen = set()
        total = 0
        for x in range(10 ** (half - 1), 10 ** half):
            s = str(x)
            s += s[:n // 2][::-1]
            if int(s) % k:
                continue
            key = "".join(sorted(s))
            if key in seen:
                continue
            seen.add(key)
            ways = (n - s.count("0")) * factorial(n - 1)
            for ch in set(s):
                ways //= factorial(s.count(ch))
            total += ways
        return total
