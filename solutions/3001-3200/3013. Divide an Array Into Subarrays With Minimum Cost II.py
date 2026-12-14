from typing import List


class Solution:
    def minimumCost(self, nums: List[int], k: int, dist: int) -> int:
        values = sorted(set(nums[1:]))
        rank = {v: i for i, v in enumerate(values, 1)}
        size = len(values)
        counts = [0] * (size + 1)
        sums = [0] * (size + 1)

        def update(x, delta):
            i = rank[x]
            while i <= size:
                counts[i] += delta
                sums[i] += delta * x
                i += i & -i

        def cheapest(need):
            # Find the rank of the last required value by Fenwick binary lifting.
            pos = total = 0
            step = 1 << (size.bit_length() - 1)
            while step:
                nxt = pos + step
                if nxt <= size and counts[nxt] < need:
                    need -= counts[nxt]
                    total += sums[nxt]
                    pos = nxt
                step >>= 1
            return total + need * values[pos]

        width = dist + 1
        best = sum(nums)
        for i in range(1, len(nums)):
            update(nums[i], 1)
            if i > width:
                update(nums[i - width], -1)
            if i >= width:
                best = min(best, cheapest(k - 1))
        return nums[0] + best
