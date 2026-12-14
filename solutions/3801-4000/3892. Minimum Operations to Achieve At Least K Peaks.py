from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        from heapq import heapify, heappop, heappush
        n = len(nums)
        if 2*k > n:
            return -1
        cost = [max(0, max(nums[i-1], nums[(i+1)%n])+1-x) for i, x in enumerate(nums)]
        heap = [(x, i) for i, x in enumerate(cost)]
        heapify(heap)
        left = [(i-1)%n for i in range(n)]
        right = [(i+1)%n for i in range(n)]
        ans = 0
        for step in range(k):
            x, i = heappop(heap)
            while cost[i] is None:
                x, i = heappop(heap)
            ans += x
            if step+1 == k:
                break
            a, b = left[i], right[i]
            cost[i] = cost[a]+cost[b]-x
            cost[a] = cost[b] = None
            left[i], right[i] = left[a], right[b]
            right[left[i]] = left[right[i]] = i
            heappush(heap, (cost[i], i))
        return ans
