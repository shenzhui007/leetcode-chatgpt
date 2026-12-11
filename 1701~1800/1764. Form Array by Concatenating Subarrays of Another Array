from typing import List

class Solution:
    def canChoose(self, groups: List[List[int]], nums: List[int]) -> bool:
        index = 0
        for group in groups:
            prefix = [0] * len(group)
            matched = 0
            for i in range(1, len(group)):
                while matched and group[i] != group[matched]:
                    matched = prefix[matched - 1]
                if group[i] == group[matched]:
                    matched += 1
                prefix[i] = matched
            matched = 0
            while index < len(nums) and matched < len(group):
                value = nums[index]
                while matched and value != group[matched]:
                    matched = prefix[matched - 1]
                if value == group[matched]:
                    matched += 1
                index += 1
            if matched < len(group):
                return False
        return True
