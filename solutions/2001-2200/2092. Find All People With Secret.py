from collections import defaultdict
from itertools import groupby
from typing import List

class Solution:
    def findAllPeople(self, n: int, meetings: List[List[int]], firstPerson: int) -> List[int]:
        def meeting_time(meeting):
            return meeting[2]

        meetings.sort(key=meeting_time)
        informed = {0, firstPerson}
        for _, simultaneous in groupby(meetings, key=meeting_time):
            graph = defaultdict(list)
            for a, b, _ in simultaneous:
                graph[a].append(b)
                graph[b].append(a)

            stack = [person for person in graph if person in informed]
            while stack:
                person = stack.pop()
                for neighbor in graph[person]:
                    if neighbor not in informed:
                        informed.add(neighbor)
                        stack.append(neighbor)
        return list(informed)
