from typing import List

class Solution:
    def latestTimeCatchTheBus(self, buses: List[int], passengers: List[int], capacity: int) -> int:
        arrivals = sorted(passengers)
        index = 0
        for departure in sorted(buses):
            boarded = 0
            while boarded < capacity and index < len(arrivals) and arrivals[index] <= departure:
                index += 1
                boarded += 1

        candidate = departure if boarded < capacity else arrivals[index - 1]
        occupied = set(arrivals)
        while candidate in occupied:
            candidate -= 1
        return candidate
