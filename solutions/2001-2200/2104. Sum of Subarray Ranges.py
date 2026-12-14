from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        length = len(nums)

        def contribution(maximum):
            stack = []
            total = 0
            for right in range(length + 1):
                while stack:
                    middle = stack[-1]
                    if right < length:
                        keep = nums[middle] >= nums[right] if maximum else nums[middle] <= nums[right]
                        if keep:
                            break
                    stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[middle] * (middle - left) * (right - middle)
                stack.append(right)
            return total

        return contribution(True) - contribution(False)
