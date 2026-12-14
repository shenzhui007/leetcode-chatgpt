from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        from collections import Counter
        counts = Counter(x for x, _ in items)
        n = len(items)
        free = {x: sum(counts[y] for y in range(x, n+1, x))-1 for x in counts}
        cheap = min(p for _, p in items)
        ans = budget//cheap
        pairs = 0
        for x, p in sorted(items, key=lambda a: a[1]):
            if p >= 2*cheap:
                break
            take = min(free[x], budget//p)
            budget -= p*take
            pairs += take
            ans = max(ans, 2*pairs+budget//cheap)
        return ans
