from typing import List


class Solution:
    def findAnswer(self, parent: List[int], s: str) -> List[bool]:
        n = len(s)
        children = [[] for _ in parent]
        for i in range(1, n):
            children[parent[i]].append(i)
        left = [0] * n
        right = [0] * n
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            if u >= 0:
                left[u] = len(order)
                stack.append(~u)
                stack.extend(reversed(children[u]))
            else:
                order.append(s[~u])
                right[~u] = len(order)

        text = "^#" + "#".join(order) + "#$"
        radius = [0] * len(text)
        center = end = 0
        for i in range(1, len(text) - 1):
            r = min(end - i, radius[2 * center - i]) if i < end else 0
            while text[i - r - 1] == text[i + r + 1]:
                r += 1
            radius[i] = r
            if i + r > end:
                center, end = i, i + r
        return [radius[a + b + 1] >= b - a for a, b in zip(left, right)]
