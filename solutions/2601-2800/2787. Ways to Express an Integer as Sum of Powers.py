class Solution:
    def numberOfWays(self, n: int, x: int) -> int:
        ways = [1] + [0] * n
        for base in range(1, n + 1):
            power = base**x
            if power > n:
                break
            for total in range(n, power - 1, -1):
                ways[total] = (ways[total] + ways[total - power]) % (10**9 + 7)
        return ways[n]
