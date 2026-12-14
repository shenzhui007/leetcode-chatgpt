from typing import List

class Solution:
    def numberOfWeeks(self, milestones: List[int]) -> int:
        total = sum(milestones)
        rest = total - max(milestones)
        return min(total,2*rest+1)
