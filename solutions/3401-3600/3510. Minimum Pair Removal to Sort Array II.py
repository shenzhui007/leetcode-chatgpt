from typing import List


class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        from heapq import heapify, heappop, heappush
        n = len(nums)
        before = list(range(-1, n-1))
        after = list(range(1, n+1))
        heap = [(nums[i]+nums[i+1], i, i+1) for i in range(n-1)]
        heapify(heap)
        bad = sum(x > y for x, y in zip(nums, nums[1:]))
        steps = 0
        while bad:
            total, i, j = heappop(heap)
            if after[i] != j or nums[i]+nums[j] != total:
                continue
            l, r = before[i], after[j]
            bad -= nums[i] > nums[j]
            if l >= 0:
                bad += (nums[l] > total) - (nums[l] > nums[i])
                heappush(heap, (nums[l]+total, l, i))
            if r < n:
                bad += (total > nums[r]) - (nums[j] > nums[r])
                before[r] = i
                heappush(heap, (total+nums[r], i, r))
            nums[i] = total
            after[i] = r
            after[j] = -1
            steps += 1
        return steps
