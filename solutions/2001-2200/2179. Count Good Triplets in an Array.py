from typing import List

class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        length = len(nums1)
        positions = [0] * length
        for i, value in enumerate(nums2):
            positions[value] = i

        tree = [0] * (length + 1)
        answer = 0
        for earlier, value in enumerate(nums1):
            position = positions[value]
            before = 0
            index = position
            while index:
                before += tree[index]
                index -= index & -index

            after = length - 1 - position - (earlier - before)
            answer += before * after
            index = position + 1
            while index <= length:
                tree[index] += 1
                index += index & -index
        return answer
