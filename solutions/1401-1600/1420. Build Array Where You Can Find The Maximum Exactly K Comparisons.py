class Solution:
    def numOfArrays(self, n: int, m: int, k: int) -> int:
        if k == 0 or k > min(n, m):
            return 0
        mod = 10**9 + 7
        ways = [[0] * (m + 1) for _ in range(k + 1)]
        ways[1] = [0] + [1] * m
        for length in range(2, n + 1):
            next_ways = [[0] * (m + 1) for _ in range(k + 1)]
            for cost in range(1, min(length, k) + 1):
                prefix = 0
                for maximum in range(1, m + 1):
                    next_ways[cost][maximum] = (
                        maximum * ways[cost][maximum] + prefix
                    ) % mod
                    prefix += ways[cost - 1][maximum]
            ways = next_ways
        return sum(ways[k]) % mod
