class Codec:
    def serialize(self, root):
        """Preorder with '#' for null children and a trailing comma."""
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
        return ",".join(tokens) + ","

    def deserialize(self, data):
        tokens = iter(data.split(","))
        first = next(tokens)
        if first == "#":
            return None

        root = TreeNode(int(first))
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
