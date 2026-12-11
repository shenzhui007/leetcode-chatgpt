from typing import List

class Solution:
    def maximumGood(self, statements: List[List[int]]) -> int:
        claims = []
        for row in statements:
            required = forbidden = 0
            for i, claim in enumerate(row):
                if claim == 1:
                    required |= 1 << i
                elif claim == 0:
                    forbidden |= 1 << i
            claims.append((required, forbidden))

        best = 0
        for candidate in range(1, 1 << len(statements)):
            total = candidate.bit_count()
            if total <= best:
                continue
            for i, (required, forbidden) in enumerate(claims):
                if candidate & (1 << i):
                    if (candidate & required) != required or candidate & forbidden:
                        break
            else:
                best = total
        return best
