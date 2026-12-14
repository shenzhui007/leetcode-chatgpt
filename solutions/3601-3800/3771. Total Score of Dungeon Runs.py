from typing import List


class Solution:
    def totalScore(self, hp: int, damage: List[int], requirement: List[int]) -> int:
        from bisect import bisect_left
        prefix = [0]
        ans = 0
        for d, r in zip(damage, requirement):
            total = prefix[-1]+d
            ans += len(prefix)-bisect_left(prefix, total+r-hp)
            prefix.append(total)
        return ans
