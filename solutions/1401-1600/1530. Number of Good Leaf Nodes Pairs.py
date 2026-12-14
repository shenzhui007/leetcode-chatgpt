class Solution:
    def countPairs(self, root: TreeNode, distance: int) -> int:
        histograms = {}
        stack = [(root, False)]
        pairs = 0
        while stack:
            node, ready = stack.pop()
            if not ready:
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))
                continue

            counts = [0] * distance
            if not node.left and not node.right:
                counts[0] = 1
            else:
                left = histograms.pop(node.left, ())
                right = histograms.pop(node.right, ())
                for i, amount in enumerate(left):
                    if amount:
                        pairs += amount * sum(right[:max(0, distance - i - 1)])
                for subtree in (left, right):
                    for depth in range(len(subtree) - 1):
                        counts[depth + 1] += subtree[depth]
            histograms[node] = counts
        return pairs
