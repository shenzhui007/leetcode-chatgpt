from typing import List


class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        counts = [0] * (n + 1)
        positions = [0] * (n + 1)

        def update(pos, delta):
            # Reverse indices so a Fenwick prefix represents a suffix of positions.
            j = n - pos
            while j <= n:
                counts[j] += delta
                positions[j] += delta * pos
                j += j & -j

        last = {}
        total = ending = 0
        for i, x in enumerate(nums):
            p = last.get(x, -1)
            # For starts after p, the distinct count d gains one, adding 2d + 1.
            j = n - p - 1
            distinct_sum = 0
            while j:
                distinct_sum += positions[j] - p * counts[j]
                j -= j & -j
            ending += 2 * distinct_sum + i - p
            total += ending
            if p >= 0:
                update(p, -1)
            update(i, 1)
            last[x] = i
        return total % 1_000_000_007
