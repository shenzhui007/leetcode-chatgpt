from bisect import bisect_right
from collections import Counter
from typing import List


class TopVotedCandidate:
    def __init__(self, persons: List[int], times: List[int]):
        self.times = times[:]
        self.leaders = []
        count = Counter()
        leader = None
        best = 0
        for person in persons:
            count[person] += 1
            if count[person] >= best:
                leader = person
                best = count[person]
            self.leaders.append(leader)

    def q(self, t: int) -> int:
        return self.leaders[bisect_right(self.times, t) - 1]
