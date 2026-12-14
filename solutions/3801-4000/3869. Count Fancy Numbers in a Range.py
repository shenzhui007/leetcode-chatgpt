class Solution:
    def countFancy(self, l: int, r: int) -> int:
        from functools import cache
        from itertools import combinations

        def good(n):
            s = str(n)
            return all(a < b for a, b in zip(s, s[1:])) or all(a > b for a, b in zip(s, s[1:]))

        @cache
        def ways(k, total):
            if not k:
                return int(good(total))
            return sum(ways(k-1, total+d) for d in range(10))

        def below(n):
            ans = total = 0
            for k, d in zip(reversed(range(len(str(n)))), map(int, str(n))):
                ans += sum(ways(k, total+x) for x in range(d))
                total += d
            return ans

        ans = below(r+1)-below(l)
        for k in range(2, 11):
            for digits in combinations("0123456789", k):
                if good(sum(map(int, digits))):
                    continue
                s = "".join(digits)
                ans += l <= int(s[::-1]) <= r
                if s[0] != "0":
                    ans += l <= int(s) <= r
        return ans
