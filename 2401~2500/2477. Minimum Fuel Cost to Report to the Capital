from typing import List

class Solution:
    def minimumFuelCost(self, roads: List[List[int]], seats: int) -> int:
        size = len(roads) + 1
        graph = [[] for _ in range(size)]
        for a, b in roads:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * size
        order = [0]
        for node in order:
            for neighbor in graph[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    order.append(neighbor)
        people = [1] * size
        fuel = 0
        for node in reversed(order[1:]):
            fuel += (people[node] + seats - 1) // seats
            people[parent[node]] += people[node]
        return fuel
