from typing import List


class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], queries: List[List[int]]) -> List[int]:
        from bisect import bisect_left
        n = len(colors)
        cuts = [i for i in range(n) if colors[i] == colors[i - 1]]
        freq = {}

        def add(d, change):
            d = d % n or n
            freq[d] = freq.get(d, 0) + change
            if not freq[d]:
                del freq[d]

        for i, x in enumerate(cuts):
            add(x - cuts[i - 1], 1)

        def toggle(x):
            i = bisect_left(cuts, x)
            remove = i < len(cuts) and cuts[i] == x
            if remove:
                cuts.pop(i)
            sign = -1 if remove else 1
            if cuts:
                a, b = cuts[i - 1], cuts[i % len(cuts)]
                add(b - a, -sign)
                add(x - a, sign)
                add(b - x, sign)
            else:
                add(n, sign)
            if not remove:
                cuts.insert(i, x)

        answer = []
        for q in queries:
            i = q[1]
            if q[0] == 1:
                answer.append(sum((d-i+1)*f for d, f in freq.items() if d >= i) if cuts else n)
            elif colors[i] != q[2]:
                colors[i] = q[2]
                toggle(i)
                toggle((i + 1) % n)
        return answer
