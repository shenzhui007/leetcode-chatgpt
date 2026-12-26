class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        # The ratio is one exactly when all elements are equal.
        ans = run = prev = 0
        for x in nums:
            run = run + 1 if x == prev else 1
            ans += run
            prev = x
        return ans
