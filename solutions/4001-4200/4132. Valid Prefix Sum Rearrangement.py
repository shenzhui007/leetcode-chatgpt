from typing import List


class Solution:
    def rearrangeArray(self, nums: List[int], k: int) -> List[int]:
        a = sorted(nums)
        total = 0
        for i, x in enumerate(a):
            total += x
            if total == k:
                if i == len(a) - 1 or a[0] == a[-1]:
                    return []
                a[0], a[i] = a[i], a[0]
                a[i], a[-1] = a[-1], a[i]
                break
        return a
