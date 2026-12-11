from collections import Counter
from typing import List

class FindSumPairs:

    def __init__(self, nums1: List[int], nums2: List[int]):
        self.first = Counter(nums1)
        self.second = list(nums2)
        self.counts = Counter(nums2)

    def add(self, index: int, val: int) -> None:
        old = self.second[index]
        self.counts[old] -= 1
        if self.counts[old] == 0:
            del self.counts[old]
        self.second[index] += val
        self.counts[self.second[index]] += 1

    def count(self, tot: int) -> int:
        return sum(freq * self.counts.get(tot - a, 0) for a, freq in self.first.items())
