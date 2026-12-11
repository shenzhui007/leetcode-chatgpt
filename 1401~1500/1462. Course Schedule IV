from typing import List

class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]],
                            queries: List[List[int]]) -> List[bool]:
        reachable = [0] * numCourses
        for before, after in prerequisites:
            reachable[before] |= 1 << after
        for intermediate in range(numCourses):
            bit = 1 << intermediate
            for start in range(numCourses):
                if reachable[start] & bit:
                    reachable[start] |= reachable[intermediate]
        return [bool(reachable[start] & (1 << end)) for start, end in queries]
