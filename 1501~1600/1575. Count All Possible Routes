from functools import cache
from typing import List

class Solution:
    def countRoutes(self, locations: List[int], start: int, finish: int, fuel: int) -> int:
        mod = 10**9 + 7
        destination = locations[finish]
        distances = [[abs(a - b) for b in locations] for a in locations]

        @cache
        def count(city, remaining):
            if abs(locations[city] - destination) > remaining:
                return 0
            routes = int(city == finish)
            for next_city, cost in enumerate(distances[city]):
                if next_city != city and cost <= remaining:
                    routes += count(next_city, remaining - cost)
            return routes % mod

        return count(start, fuel)
