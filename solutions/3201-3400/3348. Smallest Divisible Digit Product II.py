class Solution:
    def smallestNumber(self, num: str, t: int) -> str:
        from math import gcd

        def pack(x):
            digits = []
            for d in range(9, 1, -1):
                while x % d == 0:
                    digits.append(str(d))
                    x //= d
            if x == 1:
                return "".join(reversed(digits))

        base = pack(t)
        if base is None:
            return "-1"
        need = [t]
        for c in num:
            if c == "0":
                break
            need.append(need[-1] // gcd(need[-1], int(c)))
        n = len(num)
        if len(need) > n and need[-1] == 1:
            return num
        for i in range(min(n-1, len(need)-1), -1, -1):
            for d in range(int(num[i])+1, 10):
                tail = pack(need[i] // gcd(need[i], d))
                if len(tail) < n-i:
                    return num[:i] + str(d) + tail.rjust(n-i-1, "1")
        return base.rjust(n+1, "1")
