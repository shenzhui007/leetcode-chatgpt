from typing import List

class Solution:
    def maximumRemovals(self, s: str, p: str, removable: List[int]) -> int:
        removed_at = [len(removable) + 1] * len(s)
        for step, index in enumerate(removable, 1):
            removed_at[index] = step

        def feasible(k):
            j = 0
            for i, char in enumerate(s):
                if removed_at[i] > k and char == p[j]:
                    j += 1
                    if j == len(p):
                        return True
            return False

        low, high = 0, len(removable)
        while low < high:
            middle = (low + high + 1) // 2
            if feasible(middle):
                low = middle
            else:
                high = middle - 1
        return low
