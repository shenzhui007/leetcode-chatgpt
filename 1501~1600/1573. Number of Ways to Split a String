class Solution:
    def numWays(self, s: str) -> int:
        mod = 10**9 + 7
        ones = [i for i, char in enumerate(s) if char == '1']
        if len(ones) % 3:
            return 0
        if not ones:
            gaps = len(s) - 1
            return gaps * (gaps - 1) // 2 % mod
        group = len(ones) // 3
        left_choices = ones[group] - ones[group - 1]
        right_choices = ones[2 * group] - ones[2 * group - 1]
        return left_choices * right_choices % mod
