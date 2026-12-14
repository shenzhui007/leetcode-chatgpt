from typing import List


class Solution:
    def getResults(self, queries: List[List[int]]) -> List[bool]:
        size = 1 << max(q[1] for q in queries).bit_length()
        tree = [None] * (2 * size)

        def merge(a, b):
            # Each nonempty segment stores its first point, last point and widest gap.
            if a is None:
                return b
            if b is None:
                return a
            return a[0], b[1], max(a[2], b[2], b[0] - a[1])

        def insert(x):
            i = size + x
            tree[i] = (x, x, 0)
            while i > 1:
                i //= 2
                tree[i] = merge(tree[2 * i], tree[2 * i + 1])

        insert(0)
        answer = []
        for query in queries:
            x = query[1]
            if query[0] == 1:
                insert(x)
                continue

            # Gather the prefix strictly before x, using x as the final boundary.
            segment = (x, x, 0)
            i = size + x
            while i > 1:
                if i & 1:
                    segment = merge(tree[i - 1], segment)
                i //= 2
            answer.append(segment[2] >= query[2])
        return answer
