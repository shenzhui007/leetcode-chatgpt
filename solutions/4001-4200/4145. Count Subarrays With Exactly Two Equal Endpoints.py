class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        # Only consecutive occurrences of a value form a valid pair.
        velnoratis = nums
        return len(velnoratis) - len(set(velnoratis))
