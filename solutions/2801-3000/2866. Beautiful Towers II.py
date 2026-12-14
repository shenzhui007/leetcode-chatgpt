from typing import List


class Solution:
    def maximumSumOfHeights(self, maxHeights: List[int]) -> int:
        def side_sums(heights):
            stack = []
            sums = []
            total = 0
            for height in heights:
                width = 1
                while stack and stack[-1][0] > height:
                    old, count = stack.pop()
                    total -= old * count
                    width += count
                stack.append((height, width))
                total += height * width
                sums.append(total)
            return sums

        left = side_sums(maxHeights)
        right = side_sums(reversed(maxHeights))
        return max(a + b - h for a, b, h in zip(left, reversed(right), maxHeights))
