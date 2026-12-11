from typing import Optional


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Keep the original preorder format with '#' for null children."""
        if root is None:
            return ""

        tokens = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                stack.append(node.right)
                stack.append(node.left)
        return ",".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        tokens = iter(data.split(","))
        root = TreeNode(int(next(tokens)))
        # Push right first so the next token fills the left child.
        pending = [(root, "right"), (root, "left")]
        while pending:
            parent, side = pending.pop()
            token = next(tokens)
            if token != "#":
                child = TreeNode(int(token))
                setattr(parent, side, child)
                pending.append((child, "right"))
                pending.append((child, "left"))
        return root
