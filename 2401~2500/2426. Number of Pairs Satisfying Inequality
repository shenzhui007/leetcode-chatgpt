from bisect import bisect_right
from typing import List

class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        values = [a - b for a, b in zip(nums1, nums2)]
        ordered = sorted(set(values))
        rank = {value: i for i, value in enumerate(ordered, 1)}
        tree = [0] * (len(ordered) + 1)
        answer = 0
        for value in values:
            i = bisect_right(ordered, value + diff)
            while i:
                answer += tree[i]
                i -= i & -i
            i = rank[value]
            while i < len(tree):
                tree[i] += 1
                i += i & -i
        return answer
