from typing import List


class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        rank = {v: i for i, v in enumerate(vals, 1)}
        counts = [0]*(len(vals)+1)
        sums = counts.copy()

        def add(v, sign):
            i = rank[v]
            while i < len(counts):
                counts[i] += sign
                sums[i] += sign*v
                i += i & -i

        total = 0
        costs = [0]*(n+1)
        for i, v in enumerate(nums, 1):
            add(v, 1)
            total += v
            if i > x:
                old = nums[i-x-1]
                add(old, -1)
                total -= old
            if i >= x:
                pos = size = lower = 0
                step = 1 << (len(vals).bit_length()-1)
                while step:
                    j = pos+step
                    if j < len(counts) and size+counts[j] <= x//2:
                        size += counts[j]
                        lower += sums[j]
                        pos = j
                    step >>= 1
                costs[i] = total-2*lower + (2*size-x)*vals[pos]
        dp = [0]*(n+1)
        for _ in range(k):
            row = [float("inf")]*(n+1)
            for i in range(x, n+1):
                row[i] = min(row[i-1], dp[i-x]+costs[i])
            dp = row
        return dp[-1]
