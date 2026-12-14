class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        mod = 10**9 + 7
        n = max(zero, one)
        previous = [1] + [0] * n
        answer = 0
        for runs in range(1, min(zero, one) + 2):
            # Count ways to divide t identical bits into this many bounded runs.
            current = [0] * (n + 1)
            window = 0
            for t in range(runs, min(n, runs * limit) + 1):
                window += previous[t - 1]
                if t > limit:
                    window -= previous[t - limit - 1]
                current[t] = window % mod

            # Alternating runs have equal counts or differ by exactly one.
            answer += 2 * current[zero] * current[one]
            answer += current[zero] * previous[one] + previous[zero] * current[one]
            previous = current
        return answer % mod
