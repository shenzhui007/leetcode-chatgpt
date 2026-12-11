from typing import List

class Solution:
    def numberWays(self, hats: List[List[int]]) -> int:
        mod = 10**9 + 7
        interested = [[] for _ in range(41)]
        for person, choices in enumerate(hats):
            for hat in choices:
                interested[hat].append(1 << person)

        ways = [0] * (1 << len(hats))
        ways[0] = 1
        for people in interested:
            if not people:
                continue
            next_ways = ways[:]
            for mask, count in enumerate(ways):
                if count:
                    for person in people:
                        if not mask & person:
                            assigned = mask | person
                            next_ways[assigned] = (next_ways[assigned] + count) % mod
            ways = next_ways
        return ways[-1]
