from typing import List


class Solution:
    def canReachCorner(self, xCorner: int, yCorner: int, circles: List[List[int]]) -> bool:
        w, h = xCorner, yCorner
        n = len(circles)
        parent = list(range(n + 2))

        def root(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for i, (x, y, r) in enumerate(circles):
            if x*x + y*y <= r*r or (x-w)**2 + (y-h)**2 <= r*r:
                return False
            if (x <= r and y <= h) or (abs(y-h) <= r and x <= w):
                parent[root(n)] = i
            if (y <= r and x <= w) or (abs(x-w) <= r and y <= h):
                parent[root(n+1)] = i
            for j in range(i):
                a, b, t = circles[j]
                if ((x-a)**2 + (y-b)**2 <= (r+t)**2
                        and x*t + a*r < w*(r+t) and y*t + b*r < h*(r+t)):
                    parent[root(j)] = i
            if root(n) == root(n+1):
                return False
        return True
