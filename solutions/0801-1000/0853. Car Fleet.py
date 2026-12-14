from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        distance, velocity = 0, 1
        for p, v in sorted(zip(position, speed), reverse=True):
            remaining = target - p
            # Compare arrival times exactly, including fleets that meet at target.
            if remaining * velocity > distance * v:
                fleets += 1
                distance, velocity = remaining, v
        return fleets
