from typing import List


class Solution:
    def minTime(self, skill: List[int], mana: List[int]) -> int:
        from itertools import accumulate
        prefix = list(accumulate(skill, initial=0))
        start = 0
        for prev, cur in zip(mana, mana[1:]):
            start += max(prefix[i+1]*prev - prefix[i]*cur for i in range(len(skill)))
        return start + prefix[-1]*mana[-1]
