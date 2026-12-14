from typing import List


class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        xs = sorted({v for x, y, s in squares for v in (x, x+s)})
        rank = {x: i for i, x in enumerate(xs)}
        events = []
        for x, y, s in squares:
            a, b = rank[x], rank[x+s]
            events.extend([(y, 1, a, b), (y+s, -1, a, b)])
        count = [0]*(4*len(xs))
        width = count.copy()

        def update(i, l, r):
            if a <= l and r <= b:
                count[i] += delta
            else:
                mid = (l+r)//2
                if a < mid:
                    update(2*i, l, mid)
                if b > mid:
                    update(2*i+1, mid, r)
            if count[i]:
                width[i] = xs[r]-xs[l]
            elif r-l == 1:
                width[i] = 0
            else:
                width[i] = width[2*i]+width[2*i+1]

        strips = []
        prev = area = 0
        for y, delta, a, b in sorted(events):
            if width[1] and y > prev:
                size = width[1]*(y-prev)
                area += size
                strips.append((prev, width[1], size))
            update(1, 0, len(xs)-1)
            prev = y
        for y, w, size in strips:
            if area <= 2*size:
                return y + area/(2*w)
            area -= 2*size
