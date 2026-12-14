from typing import List


class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        n = len(nums)
        scores = {nums[0] + nums[1], nums[0] + nums[-1], nums[-2] + nums[-1]}
        best = 0
        for score in scores:
            # At a fixed depth, every remaining interval has the same length.
            starts = {0}
            for length in range(n, 1, -2):
                nxt = set()
                for i in starts:
                    j = i + length - 1
                    if nums[i] + nums[i + 1] == score:
                        nxt.add(i + 2)
                    if nums[i] + nums[j] == score:
                        nxt.add(i + 1)
                    if nums[j - 1] + nums[j] == score:
                        nxt.add(i)
                if not nxt:
                    break
                best = max(best, (n - length) // 2 + 1)
                starts = nxt
        return best
