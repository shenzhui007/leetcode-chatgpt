from typing import List


class Solution:
    def minOperations(self, nums: List[int], sum: int) -> int:
        target = 1 << sum
        mask = 2 * target - 1
        bound = 20 * min(len(nums), sum.bit_count())
        dp = [1]
        for x in nums:
            choices = {}
            cuts = 0
            while x:
                y, cost = x, cuts
                while y <= sum:
                    choices.setdefault(y, cost)
                    y *= 2
                    cost += 1
                x //= 2
                cuts += 1
            nxt = dp + [0] * min(20, bound + 1 - len(dp))
            for y, cost in choices.items():
                for i in range(min(len(dp), len(nxt) - cost)):
                    nxt[i + cost] |= (dp[i] << y) & mask
            dp = nxt
            for i, bits in enumerate(dp):
                if bits & target:
                    if not i:
                        return 0
                    bound = i
                    dp = dp[:i + 1]
                    break
        return next((i for i, bits in enumerate(dp) if bits & target), -1)
