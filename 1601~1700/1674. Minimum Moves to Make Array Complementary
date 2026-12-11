from typing import List

class Solution:
    def minMoves(self, nums: List[int], limit: int) -> int:
        delta = [0] * (2 * limit + 2)
        for i in range(len(nums) // 2):
            a, b = nums[i], nums[-1 - i]
            delta[min(a, b) + 1] -= 1
            delta[max(a, b) + limit + 1] += 1
            delta[a + b] -= 1
            delta[a + b + 1] += 1

        moves = best = len(nums)
        for target in range(2, 2 * limit + 1):
            moves += delta[target]
            best = min(best, moves)
        return best
