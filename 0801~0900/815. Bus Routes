from collections import defaultdict, deque
from typing import List


class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        if source == target:
            return 0

        buses_at = defaultdict(list)
        for bus, route in enumerate(routes):
            for stop in route:
                buses_at[stop].append(bus)

        queue = deque([(source, 0)])
        seen_stops = {source}
        seen_buses = set()
        while queue:
            stop, transfers = queue.popleft()
            # Each route is traversed once, regardless of its length.
            for bus in buses_at[stop]:
                if bus in seen_buses:
                    continue
                seen_buses.add(bus)
                for next_stop in routes[bus]:
                    if next_stop == target:
                        return transfers + 1
                    if next_stop not in seen_stops:
                        seen_stops.add(next_stop)
                        queue.append((next_stop, transfers + 1))
        return -1
