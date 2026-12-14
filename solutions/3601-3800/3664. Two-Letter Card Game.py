from typing import List


class Solution:
    def score(self, cards: List[str], x: str) -> int:
        from collections import Counter
        a = Counter(c for c in cards if c[0] == x and c[1] != x)
        b = Counter(c for c in cards if c[1] == x and c[0] != x)
        n, m = sum(a.values()), sum(b.values())
        p, q = max(a.values(), default=0), max(b.values(), default=0)
        both = cards.count(x+x)

        def pairs(size, high, extra):
            return min((size+extra)//2, size+extra-max(high, extra))

        return max(pairs(n, p, i)+pairs(m, q, both-i) for i in range(both+1))
