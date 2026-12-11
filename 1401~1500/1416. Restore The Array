class Solution:
    def numberOfArrays(self, s: str, k: int) -> int:
        mod = 10**9 + 7
        size = len(s)
        ways = [0] * (size + 1)
        ways[size] = 1
        max_digits = len(str(k))
        for start in range(size - 1, -1, -1):
            if s[start] == '0':
                continue
            value = 0
            for end in range(start, min(size, start + max_digits)):
                value = value * 10 + int(s[end])
                if value > k:
                    break
                ways[start] += ways[end + 1]
            ways[start] %= mod
        return ways[0]
