from typing import List


class Solution:
    def maxAmount(self, initialCurrency: str, pairs1: List[List[str]], rates1: List[float], pairs2: List[List[str]], rates2: List[float]) -> float:
        from collections import defaultdict

        def values(pairs, rates):
            g = defaultdict(list)
            for (a, b), r in zip(pairs, rates):
                g[a].append((b, r))
                g[b].append((a, 1/r))
            amount = {initialCurrency: 1.0}
            stack = [initialCurrency]
            while stack:
                a = stack.pop()
                for b, r in g[a]:
                    if b not in amount:
                        amount[b] = amount[a] * r
                        stack.append(b)
            return amount

        a = values(pairs1, rates1)
        b = values(pairs2, rates2)
        return max(a[x] / b[x] for x in a.keys() & b.keys())
