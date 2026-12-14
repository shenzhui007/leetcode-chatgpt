from collections import deque
from typing import List


class Solution:
    def minAbsoluteDifference(self, nums: List[int], x: int) -> int:
        if x == 0:
            return 0
        order = sorted(range(len(nums)), key=nums.__getitem__)
        smallest, largest = deque(), deque()
        left = 0
        best = abs(nums[0] - nums[-1])
        for i in order:
            # Track the extreme original indices in this value-sorted window.
            while smallest and smallest[-1] > i:
                smallest.pop()
            while largest and largest[-1] < i:
                largest.pop()
            smallest.append(i)
            largest.append(i)
            while largest[0] - smallest[0] >= x:
                j = order[left]
                best = min(best, nums[i] - nums[j])
                if smallest[0] == j:
                    smallest.popleft()
                if largest[0] == j:
                    largest.popleft()
                left += 1
        return best
