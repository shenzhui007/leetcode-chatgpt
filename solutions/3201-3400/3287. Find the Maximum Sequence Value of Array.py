from typing import List


class Solution:
    def maxValue(self, nums: List[int], k: int) -> int:
        def groups(seq):
            dp = [set() for _ in range(k + 1)]
            dp[0].add(0)
            result = []
            for i, x in enumerate(seq):
                for j in range(min(k, i + 1), 0, -1):
                    dp[j].update(v | x for v in dp[j - 1])
                result.append(dp[k].copy())
            return result

        left = groups(nums)
        right = groups(nums[::-1])
        return max(a ^ b for i in range(k, len(nums) - k + 1)
                   for a in left[i - 1] for b in right[-i - 1])
