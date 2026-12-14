from typing import List

class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        """
        Returns the minimum radius standard of heaters to warm all the houses

        Parameters:
            houses (List[int]): list of house positions
            heaters (List[int]): list of heater positions

        Returns:
            int: minimum radius standard of heaters
        """
        houses.sort()
        heaters.sort()
        max_radius = 0
        i = 0  # index for heaters
        for house in houses:
            while i < len(heaters) - 1 and abs(heaters[i + 1] - house) <= abs(heaters[i] - house):
                i += 1
            max_radius = max(max_radius, abs(heaters[i] - house))
        return max_radius
