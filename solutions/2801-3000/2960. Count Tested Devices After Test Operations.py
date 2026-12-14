from typing import List


class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        tested = 0
        for charge in batteryPercentages:
            if charge > tested:
                tested += 1
        return tested
