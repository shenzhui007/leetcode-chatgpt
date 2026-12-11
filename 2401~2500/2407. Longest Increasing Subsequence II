from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int], k: int) -> int:
        base = 1 << max(nums).bit_length()
        tree = [0] * (2 * base)
        for value in nums:
            left = base + max(0, value - k)
            right = base + value
            previous = 0
            while left < right:
                if left % 2:
                    previous = max(previous, tree[left])
                    left += 1
                if right % 2:
                    right -= 1
                    previous = max(previous, tree[right])
                left //= 2
                right //= 2

            i = base + value
            length = previous + 1
            while i and tree[i] < length:
                tree[i] = length
                i //= 2
        return tree[1]
