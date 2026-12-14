from functools import cache
from typing import List

class Solution:
    def maxCompatibilitySum(self, students: List[List[int]], mentors: List[List[int]]) -> int:
        m = len(students)
        scores = [[sum(a == b for a,b in zip(student,mentor)) for mentor in mentors]
                  for student in students]

        @cache
        def assign(mask):
            i = mask.bit_count()
            if i == m:
                return 0
            return max(scores[i][j] + assign(mask | (1 << j))
                       for j in range(m) if not mask >> j & 1)

        return assign(0)
