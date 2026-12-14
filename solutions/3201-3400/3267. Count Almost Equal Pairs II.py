from typing import List


class Solution:
    def countPairs(self, nums: List[int]) -> int:
        from collections import Counter
        from itertools import combinations
        seen = Counter()
        total = 0
        for x in sorted(nums):
            digits = list(str(x))
            values = {x}
            for i, j in combinations(range(len(digits)), 2):
                digits[i], digits[j] = digits[j], digits[i]
                values.add(int("".join(digits)))
                for a, b in combinations(range(i + 1, len(digits)), 2):
                    digits[a], digits[b] = digits[b], digits[a]
                    values.add(int("".join(digits)))
                    digits[a], digits[b] = digits[b], digits[a]
                digits[i], digits[j] = digits[j], digits[i]
            total += sum(seen[v] for v in values)
            seen[x] += 1
        return total
