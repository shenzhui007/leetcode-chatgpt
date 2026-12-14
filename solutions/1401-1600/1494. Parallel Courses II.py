from collections import deque
from itertools import combinations
from typing import List

class Solution:
    def minNumberOfSemesters(self, n: int, relations: List[List[int]], k: int) -> int:
        required = [0] * n
        for before, after in relations:
            required[after - 1] |= 1 << (before - 1)

        all_courses = (1 << n) - 1
        queue = deque([(0, 0)])
        seen = {0}
        while queue:
            done, semesters = queue.popleft()
            if done == all_courses:
                return semesters

            options = []
            for i, prerequisites in enumerate(required):
                course = 1 << i
                if not done & course and not prerequisites & ~done:
                    options.append(course)

            choices = (sum(options),) if len(options) <= k else map(sum, combinations(options, k))
            for chosen in choices:
                state = done | chosen
                if state not in seen:
                    seen.add(state)
                    queue.append((state, semesters + 1))
        return -1
