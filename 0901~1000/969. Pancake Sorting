from typing import List


class Solution:
    def pancakeSort(self, arr: List[int]) -> List[int]:
        values = arr[:]
        flips = []
        for size in range(len(values), 1, -1):
            index = values.index(size)
            if index == size - 1:
                continue
            if index:
                flips.append(index + 1)
                values[:index + 1] = reversed(values[:index + 1])
            flips.append(size)
            values[:size] = reversed(values[:size])
        return flips
