from typing import List


class Solution:
    def minTime(self, n: int, k: int, m: int, time: List[int], mul: List[float]) -> float:
        from heapq import heappop, heappush
        from itertools import combinations
        full = (1 << n)-1
        heap = [(0, full, 0, False)]
        seen = set()
        while heap:
            t, mask, stage, back = heappop(heap)
            if not mask:
                return t
            key = mask, stage, back
            if key in seen:
                continue
            seen.add(key)
            people = [i for i in range(n) if bool(mask >> i & 1) != back]
            for size in range(1, 2 if back else min(k, len(people))+1):
                for group in combinations(people, size):
                    d = max(time[i] for i in group)*mul[stage]
                    nxt = mask ^ sum(1 << i for i in group)
                    state = nxt, (stage+int(d))%m, not back
                    if state not in seen:
                        heappush(heap, (t+d, *state))
        return -1
