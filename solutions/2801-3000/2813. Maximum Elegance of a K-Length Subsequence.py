from typing import List


class Solution:
    def findMaximumElegance(self, items: List[List[int]], k: int) -> int:
        ordered = sorted(items, reverse=True)
        categories = set()
        duplicates = []
        total = 0
        for profit, category in ordered[:k]:
            total += profit
            if category in categories:
                duplicates.append(profit)
            categories.add(category)

        best = total + len(categories) ** 2
        for profit, category in ordered[k:]:
            if not duplicates:
                break
            if category not in categories:
                total += profit - duplicates.pop()
                categories.add(category)
                best = max(best, total + len(categories) ** 2)
        return best
