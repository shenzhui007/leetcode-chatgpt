from collections import defaultdict
from itertools import combinations
from typing import List

class Solution:
    def distinctNames(self, ideas: List[str]) -> int:
        by_initial = defaultdict(set)
        for idea in ideas:
            by_initial[idea[0]].add(idea[1:])

        answer = 0
        for first, second in combinations(by_initial.values(), 2):
            shared = len(first & second)
            answer += 2 * (len(first) - shared) * (len(second) - shared)
        return answer
