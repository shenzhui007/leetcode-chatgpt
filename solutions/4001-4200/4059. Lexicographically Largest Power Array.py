from typing import List


class Solution:
    def largestPower(self, nums: List[int]) -> List[int]:
        groups = [nums]
        ans = []
        for bit in range(14, -1, -1):
            mask = 1 << bit
            length = 0
            for i, group in enumerate(groups):
                ones = [x for x in group if x & mask]
                length += len(ones)
                if len(ones) != len(group):
                    if ones:
                        groups[i:i + 1] = [ones, [x for x in group if not x & mask]]
                    break
            ans.append(length)
        return ans
