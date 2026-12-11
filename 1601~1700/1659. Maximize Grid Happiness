from functools import cache

class Solution:
    def getMaxGridHappiness(self, m: int, n: int, introvertsCount: int, extrovertsCount: int) -> int:
        width = min(m, n)
        cells = m * n
        oldest = 3**(width - 1)
        limit = oldest * 3
        base = (0, 120, 40)
        interaction = ((0, 0, 0), (0, -60, -10), (0, -10, 40))

        @cache
        def best(position, mask, introverts, extroverts):
            if position == cells or not (introverts or extroverts):
                return 0

            left = mask % 3 if position % width else 0
            above = mask // oldest
            shifted = (mask * 3) % limit
            score = best(position + 1, shifted, introverts, extroverts)
            if introverts:
                value = base[1] + interaction[1][left] + interaction[1][above]
                score = max(score, value + best(position + 1, shifted + 1, introverts - 1, extroverts))
            if extroverts:
                value = base[2] + interaction[2][left] + interaction[2][above]
                score = max(score, value + best(position + 1, shifted + 2, introverts, extroverts - 1))
            return score

        return best(0, 0, introvertsCount, extrovertsCount)
