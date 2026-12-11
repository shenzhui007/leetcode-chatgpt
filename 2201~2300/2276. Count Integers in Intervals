class _CoverNode:
    __slots__ = ('covered', 'left', 'right')

    def __init__(self):
        self.covered = 0
        self.left = None
        self.right = None

class CountIntervals:
    def __init__(self):
        self.root = _CoverNode()

    def add(self, left: int, right: int) -> None:
        def cover(node, low, high):
            length = high - low + 1
            if node.covered == length:
                return
            if left <= low and high <= right:
                node.covered = length
                node.left = node.right = None
                return

            mid = (low + high) // 2
            if left <= mid:
                if node.left is None:
                    node.left = _CoverNode()
                cover(node.left, low, mid)
            if right > mid:
                if node.right is None:
                    node.right = _CoverNode()
                cover(node.right, mid + 1, high)

            left_count = node.left.covered if node.left else 0
            right_count = node.right.covered if node.right else 0
            node.covered = left_count + right_count
            if node.covered == length:
                node.left = node.right = None

        cover(self.root, 1, 10**9)

    def count(self) -> int:
        return self.root.covered
