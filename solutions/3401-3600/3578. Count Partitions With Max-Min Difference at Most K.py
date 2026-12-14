from typing import List


class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
        from collections import deque
        low, high = deque(), deque()
        left = 0
        prefix = [0, 1]
        for i, x in enumerate(nums):
            while low and nums[low[-1]] >= x:
                low.pop()
            while high and nums[high[-1]] <= x:
                high.pop()
            low.append(i)
            high.append(i)
            while nums[high[0]]-nums[low[0]] > k:
                if low[0] == left:
                    low.popleft()
                if high[0] == left:
                    high.popleft()
                left += 1
            ways = (prefix[-1]-prefix[left]) % 1000000007
            prefix.append((prefix[-1]+ways) % 1000000007)
        return ways
