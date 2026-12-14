from typing import List


class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        start,destination=sorted((start,destination))
        arc=sum(distance[i] for i in range(start,destination))
        return min(arc,sum(distance)-arc)
