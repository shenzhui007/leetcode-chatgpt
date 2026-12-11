from typing import Optional


class Solution:
    def sufficientSubset(self, root: Optional["TreeNode"], limit: int) -> Optional["TreeNode"]:
        if root is None:
            return None
        dummy = TreeNode(0,root)
        stack = [(root,dummy,True,0,False)]
        while stack:
            node,parent,is_left,prefix,done = stack.pop()
            if done:
                insufficient = node.left is None and node.right is None
            else:
                total = prefix + node.val
                if node.left or node.right:
                    stack.append((node,parent,is_left,prefix,True))
                    if node.right:
                        stack.append((node.right,node,False,total,False))
                    if node.left:
                        stack.append((node.left,node,True,total,False))
                    continue
                insufficient = total < limit
            if insufficient:
                if is_left:
                    parent.left = None
                else:
                    parent.right = None
        return dummy.left
