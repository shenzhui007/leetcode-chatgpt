from collections import Counter
from math import comb
from typing import List


class Solution:
    def threeSumMulti(self, arr: List[int], target: int) -> int:
        count = Counter(arr)
        values = sorted(count)
        answer = 0
        for i, a in enumerate(values):
            for b in values[i:]:
                c = target - a - b
                if c < b:
                    break
                if c not in count:
                    continue
                if a == b == c:
                    answer += comb(count[a], 3)
                elif a == b:
                    answer += comb(count[a], 2) * count[c]
                elif b == c:
                    answer += count[a] * comb(count[b], 2)
                else:
                    answer += count[a] * count[b] * count[c]
        return answer % (10**9 + 7)
