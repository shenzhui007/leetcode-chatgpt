from typing import List


class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        counts = {}
        result = []
        for value in nums:
            row = counts.get(value, 0)
            if row == len(result):
                result.append([])
            result[row].append(value)
            counts[value] = row + 1
        return result
