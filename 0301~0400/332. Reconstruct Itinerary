from collections import defaultdict
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        flights = defaultdict(list)
        for departure, arrival in tickets:
            flights[departure].append(arrival)
        # Pop the alphabetically first destination from the end in constant time.
        for destinations in flights.values():
            destinations.sort(reverse=True)

        stack = ["JFK"]
        itinerary = []
        while stack:
            destinations = flights[stack[-1]]
            if destinations:
                stack.append(destinations.pop())
            else:
                itinerary.append(stack.pop())
        itinerary.reverse()
        return itinerary
