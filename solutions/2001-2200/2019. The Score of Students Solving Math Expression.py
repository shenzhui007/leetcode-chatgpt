from typing import List
from functools import lru_cache
from math import prod

class Solution:
    def scoreOfStudents(self, s: str, answers: List[int]) -> int:
        correct = sum(prod(map(int,term.split('*'))) for term in s.split('+'))
        nums = list(map(int,s[::2]))
        ops = s[1::2]

        @lru_cache(None)
        def outcomes(i,j):
            if i == j:
                return {nums[i]}
            values = set()
            for k in range(i,j):
                left,right = outcomes(i,k),outcomes(k+1,j)
                if ops[k] == '+':
                    values.update(min(1001,a+b) for a in left for b in right)
                else:
                    values.update(min(1001,a*b) for a in left for b in right)
            return values

        possible = outcomes(0,len(nums)-1)
        return sum(5 if a == correct else 2 if a in possible else 0 for a in answers)
