from typing import List


class Solution:
    def sortableIntegers(self, nums: List[int]) -> int:
        n = len(nums)
        target = sorted(nums)
        drops = [0]
        for i in range(1, n):
            drops.append(i if nums[i] < nums[i-1] else drops[-1])

        def ok(k):
            for i in range(0, n, k):
                j = i+k
                mid = max(i, drops[j-1])
                if nums[mid:j]+nums[i:mid] != target[i:j]:
                    return False
            return True

        return sum(k for k in range(1, n+1) if n%k == 0 and ok(k))
