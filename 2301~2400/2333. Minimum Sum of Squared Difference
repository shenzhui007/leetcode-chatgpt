from typing import List

class Solution:
    def minSumSquareDiff(self, nums1: List[int], nums2: List[int], k1: int, k2: int) -> int:
        differences = sorted((abs(a - b) for a, b in zip(nums1, nums2)), reverse=True)
        differences.append(0)
        budget = k1 + k2
        for width in range(1, len(differences)):
            current = differences[width - 1]
            cost = width * (current - differences[width])
            if cost <= budget:
                budget -= cost
                continue

            quotient, remainder = divmod(budget, width)
            height = current - quotient
            leveled = (width - remainder) * height**2 + remainder * (height - 1)**2
            unchanged = sum(differences[i]**2 for i in range(width, len(differences)))
            return leveled + unchanged
        return 0
