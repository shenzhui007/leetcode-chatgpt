from typing import List


class Solution:
    def unmarkedSumArray(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        # Stable sorting preserves increasing index among equal values.
        order = sorted(range(len(nums)), key=nums.__getitem__)
        marked = [False] * len(nums)
        total = sum(nums)
        pos = 0
        answer = []
        for index, k in queries:
            if not marked[index]:
                total -= nums[index]
                marked[index] = True
            while k and pos < len(order):
                i = order[pos]
                pos += 1
                if not marked[i]:
                    total -= nums[i]
                    marked[i] = True
                    k -= 1
            answer.append(total)
        return answer
