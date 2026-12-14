class Solution:
    def kthLargestPerfectSubtree(self, root, k: int) -> int:
        sizes = []
        stack = [(root, False)]
        values = []
        while stack:
            node, done = stack.pop()
            if node is None:
                values.append(0)
            elif not done:
                stack.extend([(node, True), (node.left, False), (node.right, False)])
            else:
                a, b = values.pop(), values.pop()
                if a == b and a >= 0:
                    sizes.append(2 * a + 1)
                    values.append(sizes[-1])
                else:
                    values.append(-1)
        sizes.sort()
        return sizes[-k] if k <= len(sizes) else -1
