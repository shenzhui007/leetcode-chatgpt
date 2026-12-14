class Solution:
    def countBalancedPermutations(self, num: str) -> int:
        from math import factorial
        mod = 1000000007
        total = sum(map(int, num))
        if total % 2:
            return 0
        velunexorai = num
        n = len(num)
        k = n // 2
        target = total // 2
        dp = [[0] * (target + 1) for _ in range(k + 1)]
        dp[0][0] = 1
        for x in map(int, velunexorai):
            for j in range(k, 0, -1):
                for s in range(x, target + 1):
                    dp[j][s] = (dp[j][s] + dp[j-1][s-x]) % mod
        ways = dp[k][target] * factorial(k) * factorial(n-k)
        for d in set(num):
            ways = ways * pow(factorial(num.count(d)), -1, mod) % mod
        return ways % mod
