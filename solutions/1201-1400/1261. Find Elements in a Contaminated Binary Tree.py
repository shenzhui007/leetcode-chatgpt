from typing import Optional


class FindElements:
    def __init__(self, root: Optional["TreeNode"]):
        self.values=set()
        stack=[(root,0)] if root else []
        while stack:
            node,value=stack.pop()
            node.val=value
            self.values.add(value)
            if node.left:
                stack.append((node.left,2*value+1))
            if node.right:
                stack.append((node.right,2*value+2))

    def find(self, target: int) -> bool:
        return target in self.values
