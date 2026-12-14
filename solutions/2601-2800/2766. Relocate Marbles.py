from typing import List


class Solution:
    def relocateMarbles(self, nums: List[int], moveFrom: List[int],
                        moveTo: List[int]) -> List[int]:
        occupied = set(nums)
        for src, dst in zip(moveFrom, moveTo):
            occupied.remove(src)
            occupied.add(dst)
        return sorted(occupied)
