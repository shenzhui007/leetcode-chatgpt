from collections import deque


class CBTInserter:
    def __init__(self, root: "TreeNode"):
        self.root = root
        self.candidates = deque()
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node.left is None or node.right is None:
                self.candidates.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    def insert(self, val: int) -> int:
        parent = self.candidates[0]
        node = TreeNode(val)
        if parent.left is None:
            parent.left = node
        else:
            parent.right = node
            self.candidates.popleft()
        self.candidates.append(node)
        return parent.val

    def get_root(self) -> "TreeNode":
        return self.root
