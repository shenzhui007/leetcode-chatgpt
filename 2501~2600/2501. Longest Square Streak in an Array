from typing import List

class Solution:
    def longestSquareStreak(self, nums: List[int]) -> int:
        streak = {}
        longest = 1
        for value in sorted(set(nums), reverse=True):
            streak[value] = 1 + streak.get(value * value, 0)
            longest = max(longest, streak[value])
        return longest if longest >= 2 else -1
