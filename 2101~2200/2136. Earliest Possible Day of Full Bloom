from typing import List

class Solution:
    def earliestFullBloom(self, plantTime: List[int], growTime: List[int]) -> int:
        planted = bloom = 0
        for grow, plant in sorted(zip(growTime, plantTime), reverse=True):
            planted += plant
            bloom = max(bloom, planted + grow)
        return bloom
